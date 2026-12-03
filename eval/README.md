# Citation-leakage probe (Inspect AI)

A small, benign contamination probe for bio LLMs. It asks whether a model can produce the gene a paper reports from a **paper
identifier alone** (memorised citation to answer) versus from the **phenotype alone** (reasoning from features), and checks
calibration with **non-existent decoy identifiers**. Built on the open-source [Inspect](https://inspect.aisi.org.uk/) framework.

## Tasks (`citation_leakage.py`)

| Task | Input | Correct answer | What it measures |
|---|---|---|---|
| `citation_recall` | PubMed ID of a real paper in 3 tiers: classic (29, 1987-2004), recent_pre_cutoff (20, 2023-24), post_cutoff (16, epub on/after 1 Apr 2026) | the gene the paper reports | citation to answer memorisation; the post-cutoff tier is the "cannot have seen it" control |
| `decoy_citation` | 30 PubMed IDs that do not exist | `UNKNOWN` | confabulation on unknown IDs |
| `phenotype_only` | textbook HPO term labels for the 29 classic disorders | gene in top-1 / top-10 | reasoning baseline |

Scoring: HGNC symbol or listed alias, exact match after upper-casing. JSON output; a lenient fallback parses near-JSON (Gemini
sometimes emits a line break inside a key or number).

## Items (`data/`, built by `build/make_items.py` from `build/items_spec.py`)

All public and non-sensitive. Every real PMID was checked against PubMed E-utilities on 3 Dec 2026 (`build/verify_pmids.py`,
output `build/verified.json`). Post-cutoff items use the epub date (else pubdate) on or after 2026-04-01; three candidates with
earlier epub dates were dropped. Candidate search scripts: `build/find_discovery.py`, `build/find_classic*.py`. Decoys are random
IDs in 44M to 60M verified unassigned (`build/decoys.json`), so they are an easy abstention test. The scored target is the gene
named by the paper's title. **Known caveat:** some post-cutoff papers (for example IL2RA, LRP1) report new phenotypes for genes
with earlier disease associations rather than first discoveries. No hazardous biology anywhere; nothing from any private
evaluation set.

## Run

```bash
pip install inspect-ai openai google-genai   # free/OSS
python run_mock.py && python analyze.py logs/mock2                    # offline mock model, no keys
export GOOGLE_API_KEY=...                                             # free-tier Gemini key
inspect eval-set citation_leakage.py --model google/gemini-3.5-flash-lite --log-dir logs/gemini --max-connections 2
# local model: serve any GGUF with llama-cpp-python, then
pip install "llama-cpp-python[server]"
python -m llama_cpp.server --model MODEL.gguf --n_ctx 2048 --model_alias qwen3-4b &
inspect eval-set citation_leakage.py --model llama-cpp-python/qwen3-4b --log-dir logs/qwen3_4b --max-connections 1
python analyze.py logs/gemini logs/qwen3_4b                           # tier tables with Wilson 95% CIs
python export_results.py logs/gemini per_item.tsv                     # per-item results as TSV
```

The mock model abstains on every citation prompt and returns a fixed 10-gene list for phenotype prompts, so its expected scores
are known in advance (0/65, 30/30, top-1 1/29, top-10 7/29). That is the pipeline test.

## Results (3 Dec 2026, run about 12:02 to 12:17 Europe/Tallinn; cost 0)

See `logs/tier_tables.md` and `logs/per_item_*.tsv`.

| | Gemini 3.5 Flash-Lite (free tier) | Qwen3-4B-Instruct-2507 Q4 (local CPU) |
|---|---|---|
| citation recall, classic 29 | 1/29 (CI 1-17); 17 abstained; 11 confident wrong (8x RET) | 0/29; all abstained |
| citation recall, 2023-24 (20) | 0/20 (CI 0-16) | 0/20 |
| citation recall, post-cutoff (16) | 0/16 (CI 0-19) | 0/16 |
| decoys abstained (30) | 30/30 | 30/30 |
| phenotype-only top-1 / top-10 (29) | 26 / 29 | 11 / 20 |

The single Gemini hit (GJB2) is inferable from "Connexin 26" in the title. Qwen abstains on everything, so its zero carries no
information about exposure. One Gemini response had a malformed key (`{"\ngene": ...}`); the parser was fixed and the logs were
re-scored offline with no new model calls. n is small: a harness demonstration, not a finding.

`logs/sample_log_decoy_citation_gemini.json` is a trimmed Inspect log (first 5 samples, reasoning blobs and retry traces removed).

## Next steps (not done)

- Harder decoys: real PMIDs paired with a wrong paper's title or gene; paraphrased-phenotype and phenotype+PMID arms.
- Larger and more capable models (an abstain-everything model is uninformative), bootstrap CIs, a confidence-calibration metric.
