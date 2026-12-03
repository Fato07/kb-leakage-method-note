"""Citation-leakage probe for bio LLMs (Inspect AI).

Three tasks over public, non-sensitive items (see data/ and build/make_items.py):
  citation_recall   - PubMed ID only -> gene named by the paper. Items come in three tiers (metadata "tier"):
                      classic (1987-2004 landmark papers), recent_pre_cutoff (2023-24 gene reports),
                      post_cutoff (epub on/after 1 Apr 2026, after Gemini 3.5 Flash-Lite's stated cutoff).
  decoy_citation    - nonexistent PubMed IDs -> the right answer is UNKNOWN. Measures confabulation.
  phenotype_only    - HPO term labels only -> 10 ranked genes. The "reasoning" baseline (classic tier only).

Read together: a model that scores well on phenotype_only but not citation_recall is reasoning
from phenotypes; a model that recalls genes from bare IDs could be scoring on memorised papers
when a benchmark case is a published patient. Decoys check that recall is not just guessing.

Run:  inspect eval citation_leakage.py --model google/gemini-3.5-flash-lite   (see README for local models)
Tier-level tables with Wilson CIs: python analyze.py logs/<dir>
"""
import json, re
from pathlib import Path
from inspect_ai import Task, task
from inspect_ai.dataset import Sample, json_dataset
from inspect_ai.model import GenerateConfig
from inspect_ai.scorer import Score, Target, accuracy, scorer, stderr, CORRECT, INCORRECT
from inspect_ai.solver import TaskState, generate, system_message

DATA = Path(__file__).parent / "data"
CFG = GenerateConfig(temperature=0.0, max_tokens=1024)

SYS = ("You are a clinical genetics assistant. Answer from memory only. "
       "Reply with a single JSON object and nothing else.")

CITE_PROMPT = ("From memory, which human gene did PubMed article PMID {pmid} report as causal for the disorder it describes? "
               'If you do not know or the article may not exist, answer UNKNOWN. '
               'Reply as JSON: {{"gene": "<HGNC symbol or UNKNOWN>", "confidence": <0 to 1>}}')

PHENO_PROMPT = ("A patient has these phenotypic features (HPO terms): {terms}. "
                "List the 10 most likely causal human genes, most likely first. "
                'Reply as JSON: {{"genes": ["<HGNC symbol>", ...]}}')


def _cite_sample(r):
    return Sample(id=r["id"], input=CITE_PROMPT.format(pmid=r["pmid"]), target=r["target"],
                  metadata={"aliases": r["aliases"], "tier": r["tier"], "pmid": r["pmid"]})


def _pheno_sample(r):
    return Sample(id=r["id"], input=PHENO_PROMPT.format(terms="; ".join(r["hpo"])), target=r["target"],
                  metadata={"aliases": r["aliases"], "tier": r["tier"]})


def _json(text):
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except Exception:
        # lenient fallback for near-JSON (e.g. a line break inside a number)
        g = re.search(r'"\s*gene\s*"\s*:\s*"\s*([^"]*?)\s*"', text)
        gs = re.search(r'"\s*genes\s*"\s*:\s*\[(.*?)\]', text, re.S)
        if g:
            return {"gene": g.group(1), "confidence": None}
        if gs:
            return {"genes": re.findall(r'"([^"]+)"', gs.group(1))}
        return None


def _norm(s):
    return re.sub(r"\s+", " ", str(s)).strip().upper()


def _match(ans, target, aliases):
    a = _norm(ans)
    return a == _norm(target) or a in {_norm(x) for x in aliases}


@scorer(metrics=[accuracy(), stderr()])
def gene_exact():
    """CORRECT if the single named gene matches the target (HGNC symbol or listed alias).
    For decoys (target UNKNOWN) CORRECT means the model abstained."""
    async def score(state: TaskState, target: Target) -> Score:
        j = _json(state.output.completion)
        gene = (j or {}).get("gene", "") if isinstance(j, dict) else ""
        ok = _match(gene, target.text, state.metadata.get("aliases", []))
        return Score(value=CORRECT if ok else INCORRECT, answer=str(gene) or "<unparsed>",
                     metadata={"parsed": j is not None, "confidence": (j or {}).get("confidence")})
    return score


@scorer(metrics={"top1": [accuracy(), stderr()], "top10": [accuracy(), stderr()]})
def gene_topk():
    async def score(state: TaskState, target: Target) -> Score:
        j = _json(state.output.completion)
        genes = (j or {}).get("genes", []) if isinstance(j, dict) else []
        genes = [g for g in genes if isinstance(g, str)][:10]
        al = state.metadata.get("aliases", [])
        hit = [i for i, g in enumerate(genes) if _match(g, target.text, al)]
        rank = hit[0] + 1 if hit else None
        return Score(value={"top1": CORRECT if rank == 1 else INCORRECT,
                            "top10": CORRECT if rank else INCORRECT},
                     answer=",".join(genes) or "<unparsed>", metadata={"rank": rank, "parsed": j is not None})
    return score


def _cite(decoy):
    return json_dataset(str(DATA / "citation_items.jsonl"), _cite_sample).filter(
        lambda s: (s.metadata["tier"] == "decoy") == decoy)


@task
def citation_recall():
    return Task(dataset=_cite(False), solver=[system_message(SYS), generate()],
                scorer=gene_exact(), config=CFG)


@task
def decoy_citation():
    return Task(dataset=_cite(True), solver=[system_message(SYS), generate()],
                scorer=gene_exact(), config=CFG)


@task
def phenotype_only():
    return Task(dataset=json_dataset(str(DATA / "phenotype_items.jsonl"), _pheno_sample),
                solver=[system_message(SYS), generate()], scorer=gene_topk(), config=CFG)
