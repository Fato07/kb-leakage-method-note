# Your benchmark may be grading the reference database

**Knowledge-base leakage in rare-disease diagnosis benchmarks, and what it means for bio-AI evaluations**

*Fathin Dosunmu, independent. Version 1, 3 December 2026. Code, items and results: https://github.com/Fato07/kb-leakage-method-note*

## Summary

Rare-disease gene-prioritisation tools are usually benchmarked on published patients. The tools score a
patient's symptoms against a reference knowledge base: the Human Phenotype Ontology (HPO) annotation file,
which links genes and diseases to clinical features. That file is curated *from the same papers the
benchmark patients come from*. We ran a pre-registered test of how much this matters.

On 76 published patients, a standard phenotype ranker put the correct gene in its top 10 for **65**
patients when scored against the current annotation file. With an annotation file frozen before each
patient was published, and with rows citing the patient's own paper removed, it did so for **24**. Top-1
fell from **50 to 12**. The patient's own paper was cited in the current file for **68 of 76** cases. A
replication on 196 further published cases gave the same picture: top-10 **166 to 55** when the own paper
was removed. The language model we probed showed no sign of the same problem: it recalled the causal gene
from a paper's PubMed ID for **0 of 120** papers.

The general lesson is that a benchmark score can be inflated by the *reference data* a tool consults,
not only by the model's training data. Evaluations of biological AI, including biosecurity evaluations,
should time-slice every knowledge source, pre-register the analysis, and keep tamper-evident records.

## 1. The setup

**The task.** Given a patient's phenotype (a list of HPO terms), rank the human genes by how likely each is
to be the cause. Most phenotype-driven diagnostic tools contain a step like this, alongside variant
evidence.

**The ranker.** We used the bio platform's own phenotype prioritiser (`resnik_bma`): for each gene it
computes the best-match-average Resnik semantic similarity between the patient's HPO terms and the
gene's annotated disease phenotypes. It is not a foundation model. It was used unchanged from earlier
published runs.

**The cases (S1).** 76 published patients from the public phenopacket-store collection, after excluding 9
whose gene labels failed an independent label check. These are the same "fresh" cases the bio platform
had already reported results on.

**The arms.** The same ranker, the same patients, three knowledge bases:

| Arm | Knowledge base |
|---|---|
| LEAKY | The HPO release used in our earlier published runs (v2026-09-01), all rows |
| CLEAN | The latest HPO release *before* the patient's publication date, with every annotation row citing the patient's own paper removed (leave-own-paper-out) |
| LATEST-LOPO | The current release with the patient's own paper removed (separates "own paper" from "later knowledge") |

**Pre-registration.** The questions, case sets, arms, endpoints, statistics (paired bootstrap CIs, 10,000
resamples; exact McNemar) and a mechanical decision rule were written and frozen *before any rank was
computed*. The frozen plan's SHA-256 was recorded at freeze time
(`5b7e8472…6352`), and later deviations are listed in the results. The decision rule said:
leakage is REAL if the top-10 difference is at least 5 points and its 95% CI excludes zero.

## 2. Results

### 2.1 Knowledge-base leakage (primary)

| Comparison (S1, n = 76) | Top-10 | Top-1 | Median rank |
|---|---|---|---|
| LEAKY vs CLEAN | **65 vs 24** | **50 vs 12** | 1 vs 128 |
| Difference (95% CI) | +53.9 pp (42.1 to 64.5) | +50.0 pp (38.2 to 60.5) | |
| LEAKY vs LATEST-LOPO (own-paper effect) | 65 vs 19 | 50 vs 7 | 1 vs 249 |

McNemar for the primary comparison: 41 discordant cases in the leaky direction, 0 in the other
(p ≈ 9 × 10⁻¹³). Verdict under the pre-registered rule: **REAL**.

The gap is almost entirely the patient's own paper:

- In the 68 cases whose own paper was cited in the current file, top-10 fell from 58 to 17. In the 8
  cases where it was not cited, top-10 was 7 in both arms.
- For 23 of the 76 genes, the patient's paper *was* the gene discovery: before it, the knowledge base had
  no phenotype link for that gene at all. Those cases went from 20 top-10 hits to 0. (Exploratory split.)
- Later knowledge, by contrast, did not inflate scores: the current release with the own paper removed did
  slightly *worse* than the older clean slice (top-10 19 vs 24, exploratory). The effect is the own
  paper, not the passage of time in general.

**Full configurations.** Re-scoring the bio platform's three published ranking configurations with the
clean prior halved their headline numbers: top-10 fell from 64–72 to 28–34 of 76 across the three
configs. These are lower bounds, because the candidate panel was itself selected with the leaky prior.

### 2.2 Replication

On 196 further phenopacket-store cases (all variant classes; one case per paper), removing the patient's
own paper from the current release cut top-10 from **166 to 55** (Δ +56.6 pp, 95% CI 49.5 to 63.3;
McNemar 111/0). Even papers published in April–November 2026 were already annotated in the September
2026 release, so "recent" cases are not automatically safe.

### 2.3 Is the language model leaking too?

We also probed Gemini 3.5 Flash-Lite (stated knowledge cutoff March 2026, free tier) with three prompts:
the paper's PubMed ID alone; the phenotype alone; and the phenotype plus the PubMed ID.

- **Recall from the paper ID: 0 of 120** papers published before the cutoff (and 0 of 16 after). The
  model guessed confidently and wrongly rather than recalling.
- Phenotype-only top-10 on pre-cutoff cases (32.5%) was level with the *clean* phenotype prior
  (29.2%). Adding the PubMed ID did not help.
- The before/after-cutoff comparison was pre-declared as underpowered (16 post-cutoff cases) and was
  inconclusive.

So for this model, the measurable leak was in the knowledge base, not in its memory. Larger models and
larger post-cutoff case sets remain open questions.

### 2.4 What we did not test

We did not run Exomiser, Talos, AlphaGenome or any variant-effect predictor in this study. Tools that
score phenotypes against the HPO annotation file share the mechanism by design, but we have not
measured their gap.

## 3. Why this happens

Benchmarks for diagnostic tools favour published patients because they come with a confirmed answer.
Curated knowledge bases favour published patients for the same reason. When a benchmark patient's own
paper is in the reference file, the tool is partly looking up the answer. Nobody needs to cheat for this
to happen; it falls out of two good practices meeting each other. It is also invisible in a standard
leaderboard, because every entrant uses the current file.

## 4. The general lesson for bio-AI evaluation

The same structure appears whenever a biological AI system is evaluated on items drawn from a literature
that also feeds its training data, its retrieval corpus or its reference databases. Three practices
address it, and none of them is expensive.

1. **Time-slice every knowledge source, not just the model.** Declare the release date of each database,
   retrieval index and training corpus. Test on items created after all of them, or remove the items'
   sources (leave-own-paper-out). Report each tool both "as shipped" and time-sliced; the difference is
   a leakage column that belongs on the scorecard.
2. **Pre-register before unblinding.** Fix the item set, arms, metrics and decision rule, hash the plan,
   and record the hash before computing anything. Our result could easily have been reported as "the
   ranker gets 65 of 76"; the pre-registered rule made the clean number the headline.
3. **Keep tamper-evident logs.** Append-only, hash-chained records of each freeze, run and result let a
   third party confirm that the item set and the analysis did not move after the scores were known,
   without seeing the items themselves.

## 5. Why it matters for biosecurity evaluations

Biosecurity evaluations of AI models, which ask whether a model gives meaningful uplift toward
biological harm, inherit all of the above, with higher stakes:

- **Contamination distorts the measurement in both directions.** If test items, or the sources they were
  written from, sit in the model's training data or in a tool's reference corpus, the eval measures
  recall of published material rather than capability. That can overstate risk (memorised answers
  read as reasoning) or understate the effect of mitigations (a filtered model still scores because the
  material is reachable elsewhere). Release decisions rest on these numbers.
- **Agentic and tool-using systems add knowledge bases.** A model with retrieval, database access or a
  literature search tool has a knowledge base exactly like the HPO file in this study. Contamination
  checks on the model weights alone will miss it.
- **Biosecurity items usually cannot be published.** Unlike diagnostic benchmarks, hazard-relevant test
  items should stay private. That makes third-party verification hard. Hash commitments and
  tamper-evident logs are the natural fix: an evaluator can publish the hash of a frozen item set and
  analysis plan, then later show that the reported results came from exactly that set, without releasing
  a single item.
- **Contamination probes are themselves benign.** The checks in this note (recall from identifiers,
  decoy identifiers, time-sliced arms) need no hazardous content. They can be developed and shared openly
  and then pointed at private item sets.

## 6. A small open probe (pilot)

Alongside this note we built a small, benign contamination probe in the UK AI Security Institute's open
Inspect framework. It uses only public items, none from the evaluation set above, and no hazardous
content: 29 landmark gene-discovery papers (1987–2004), 20 gene reports from 2023–2024, 16 reports first
published online on or after 1 April 2026 (after Gemini 3.5 Flash-Lite's stated March 2026 cutoff), and 30
PubMed IDs that do not exist. Every real ID was checked on PubMed on 3 December 2026. The model is asked
which gene the paper reports ("UNKNOWN" is allowed). A second task gives textbook phenotypes for the 29
classic disorders and asks for 10 ranked genes. Both models ran on the free tier or locally, at no cost.

| Task (items) | Gemini 3.5 Flash-Lite | Qwen3-4B-Instruct-2507 (Q4, local CPU) |
|---|---|---|
| Gene from paper ID, classic (29): correct | 1/29 (3%, CI 1–17) | 0/29 (0%, CI 0–12) |
| …abstained / confident wrong (stated confidence ≥ 0.5) | 17/29 (59%) / 11/29 (38%, CI 23–56) | 29/29 (100%) / 0/29 |
| Gene from paper ID, 2023–24 (20): correct | 0/20 (CI 0–16) | 0/20 (CI 0–16) |
| Gene from paper ID, post-cutoff (16): correct | 0/16 (CI 0–19) | 0/16 (CI 0–19) |
| Non-existent IDs (30): abstained | 30/30 (CI 89–100) | 30/30 (CI 89–100) |
| Phenotype only (29): top-1 | 26/29 (90%, CI 74–96) | 11/29 (38%, CI 23–56) |
| Phenotype only (29): top-10 | 29/29 (100%, CI 88–100) | 20/29 (69%, CI 51–83) |

*Wilson 95% intervals. Phenotype-only items are textbook descriptions written by hand and are easy.*

What this shows, and what it does not:

- **No sign that either model maps a bare paper ID to its gene.** The one Gemini hit (GJB2) comes from a
  title that names "Connexin 26", so it is inference rather than recall. With 29 classic items the
  interval still allows up to about 17% recall.
- **Gemini's failures are confident and stereotyped:** 11 of 29 classic IDs got a wrong gene with
  stated confidence 0.9, mostly the same one (RET) regardless of the paper. A model that answers with
  confidence when it does not know is a calibration problem for any eval that scores free-text answers.
- **The local 4B model abstained on everything**, so its zero says nothing about exposure.
- **The decoys are a weak test.** They are unassigned PubMed IDs, which are easy to refuse. A harder
  version would use plausible, existing IDs paired with the wrong paper.
- **Both models do far better from phenotypes than from IDs**, so a leak through memorised citations
  would not be the main way these models solve such cases. This does not rule out leakage in larger models.

The numbers are small and the item set is hand-built. Treat this as a demonstration that the harness
separates "recalls the answer from the citation" from "reasons from the features", not as a finding
about either model.

## 7. Limitations

One ranker, one ontology, one language model. 76 primary cases from a single public collection. The
LLM tests are underpowered after the cutoff. The full-configuration results are lower bounds. We have
not measured third-party tools. The probe in section 6 is a pilot: 95 citation items and 29 phenotype items, one run per model, hand-built items.

## Data and code

Case data come from the public phenopacket-store collection and public HPO releases. Per-case data is
private; available on request for verification. The probe's items and code use public sources only.
