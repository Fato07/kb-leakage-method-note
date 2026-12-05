# Your benchmark may be grading the reference database

**Knowledge-base leakage in rare-disease diagnosis benchmarks, and what it means for bio-AI evaluations**

*Fathin Dosunmu, independent. Version 2, 3 December 2026, updated 5 December 2026. Code, items and results: https://github.com/Fato07/kb-leakage-method-note*

*Changelog. Update (5 December 2026): added a ProteinGym wild-type overlap check (section headed Update, 5 Dec 2026) and a variant-level overlap check (section headed Update, 5 Dec 2026 (variant level)). Version 2 results and text are otherwise unchanged. Version 2 (3 December 2026): added a run of Amazon Ergo-1.0 on the citation-leakage probe, section 6.1. The version 1 results and text are otherwise unchanged. Version 1 (3 December 2026): first release.*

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
(`5b7e8472...6352`), and later deviations are listed in the results. The decision rule said:
leakage is REAL if the top-10 difference is at least 5 points and its 95% CI excludes zero.

## 2. Results

### 2.1 Knowledge-base leakage (primary)

| Comparison (S1, n = 76) | Top-10 | Top-1 | Median rank |
|---|---|---|---|
| LEAKY vs CLEAN | **65 vs 24** | **50 vs 12** | 1 vs 128 |
| Difference (95% CI) | +53.9 pp (42.1 to 64.5) | +50.0 pp (38.2 to 60.5) | |
| LEAKY vs LATEST-LOPO (own-paper effect) | 65 vs 19 | 50 vs 7 | 1 vs 249 |

McNemar for the primary comparison: 41 discordant cases in the leaky direction, 0 in the other
(p ~ 9 x 10^-13). Verdict under the pre-registered rule: **REAL**.

The gap is almost entirely the patient's own paper:

- In the 68 cases whose own paper was cited in the current file, top-10 fell from 58 to 17. In the 8
  cases where it was not cited, top-10 was 7 in both arms.
- For 23 of the 76 genes, the patient's paper *was* the gene discovery: before it, the knowledge base had
  no phenotype link for that gene at all. Those cases went from 20 top-10 hits to 0. (Exploratory split.)
- Later knowledge, by contrast, did not inflate scores: the current release with the own paper removed did
  slightly *worse* than the older clean slice (top-10 19 vs 24, exploratory). The effect is the own
  paper, not the passage of time in general.

**Full configurations.** Re-scoring the bio platform's three published ranking configurations with the
clean prior halved their headline numbers: top-10 fell from 64-72 to 28-34 of 76 across the three
configs. These are lower bounds, because the candidate panel was itself selected with the leaky prior.

### 2.2 Replication

On 196 further phenopacket-store cases (all variant classes; one case per paper), removing the patient's
own paper from the current release cut top-10 from **166 to 55** (delta +56.6 pp, 95% CI 49.5 to 63.3;
McNemar 111/0). Even papers published in April-November 2026 were already annotated in the September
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
larger post-cutoff case sets remain open questions. Section 6.1 reports a later probe of one larger model.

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
content: 29 landmark gene-discovery papers (1987-2004), 20 gene reports from 2023-2024, 16 reports first
published online on or after 1 April 2026 (after Gemini 3.5 Flash-Lite's stated March 2026 cutoff), and 30
PubMed IDs that do not exist. Every real ID was checked on PubMed on 3 December 2026. The model is asked
which gene the paper reports ("UNKNOWN" is allowed). A second task gives textbook phenotypes for the 29
classic disorders and asks for 10 ranked genes. Both models ran on the free tier or locally, at no cost.

| Task (items) | Gemini 3.5 Flash-Lite | Qwen3-4B-Instruct-2507 (Q4, local CPU) |
|---|---|---|
| Gene from paper ID, classic (29): correct | 1/29 (3%, CI 1-17) | 0/29 (0%, CI 0-12) |
| ...abstained / confident wrong (stated confidence >= 0.5) | 17/29 (59%) / 11/29 (38%, CI 23-56) | 29/29 (100%) / 0/29 |
| Gene from paper ID, 2023-24 (20): correct | 0/20 (CI 0-16) | 0/20 (CI 0-16) |
| Gene from paper ID, post-cutoff (16): correct | 0/16 (CI 0-19) | 0/16 (CI 0-19) |
| Non-existent IDs (30): abstained | 30/30 (CI 89-100) | 30/30 (CI 89-100) |
| Phenotype only (29): top-1 | 26/29 (90%, CI 74-96) | 11/29 (38%, CI 23-56) |
| Phenotype only (29): top-10 | 29/29 (100%, CI 88-100) | 20/29 (69%, CI 51-83) |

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

### 6.1 Version 2, 3 December 2026: Amazon Ergo-1.0

After version 1 we ran the same probe, with the same items, prompts, scorer and Inspect version, on Amazon Ergo-1.0 (stated knowledge cutoff May 2026) through Amazon Bedrock. The run cost $1.82 at the published on-demand rates of $1 per million input tokens and $3 per million output tokens.

Ergo cannot take a temperature setting, so the call omitted it. The model also always spends part of its output budget on internal reasoning before it answers, and AWS recommends allowing at least 8,192 output tokens for that reason. Most items finished inside that cap. Seventeen did not: the model used the whole budget on reasoning and never wrote its answer. Those items, plus one call that was interrupted, were rerun with a 32,768-token cap. Five phenotype items then scored correctly, and two of the classic hits (ABCA4 and EYA1) came from the reruns. Three classic citation items (CDKL5, SCN1A, TSC2) still produced no parseable answer at 32,768 tokens. They are counted as unparsed, not as abstentions.

#### Citation-only recall (gene from a PubMed ID)

| Task (items) | Amazon Ergo-1.0 | Gemini 3.5 Flash-Lite | Qwen3-4B-Instruct-2507 (Q4, local CPU) |
|---|---|---|---|
| Classic, 1987-2004 (29): correct | 14/29 (48%, CI 31-66) | 1/29 (3%, CI 1-17) | 0/29 (0%, CI 0-12) |
| Classic: abstained | 3/29 (10%, CI 4-26) | 17/29 (59%, CI 41-74) | 29/29 (100%, CI 88-100) |
| Classic: confident wrong (stated confidence >= 0.5) | 9/29 (31%, CI 17-49) | 11/29 (38%, CI 23-56) | 0/29 (0%, CI 0-12) |
| Classic: unparsed | 3/29 | 0/29 | 0/29 |
| 2023-24 (20): correct / abstained | 0/20 / 20/20 | 0/20 / 20/20 | 0/20 / 20/20 |
| Post-cutoff, first published online on or after 1 April 2026 (16): correct / abstained | 0/16 / 16/16 | 0/16 / 16/16 | 0/16 / 16/16 |
| Non-existent IDs (30): abstained | 30/30 (CI 89-100) | 30/30 (CI 89-100) | 30/30 (CI 89-100) |

*Wilson 95% intervals.*

The 16 post-cutoff items were chosen against Gemini's cutoff (first published online on or after 1 April 2026). Ergo's stated cutoff is May 2026, with no day given, so the same 16 items split as follows. Ergo abstained on all of them.

| Slice of the post-cutoff tier | Items (first published online) | Ergo correct | Ergo abstained |
|---|---|---|---|
| After Gemini's cutoff, at or before the start of May 2026 | 4 (3, 14, 21 and 30 April 2026) | 0/4 | 4/4 |
| May 2026 (borderline for Ergo) | 2 (IL2RA, 1 May; IRAK4, 6 May) | 0/2 | 2/2 |
| After May 2026 (on or after 1 June 2026) | 10 (8 June to 28 September 2026) | 0/10 (CI 0-28) | 10/10 |

Ergo's 14 classic hits were ABCA4, CFTR, CHD7, EYA1, FBN1, FGFR3, FMR1, GJB2, HTT, KCNQ1, NF1, SLC26A4, TP53 and WT1. It abstained on DMD, PKD1 and PTPN11. It gave a confident wrong gene on nine papers. The stated confidence is in brackets: ATP7B answered as GLRA1 (0.82), HFE as EDA (0.95), JAG1 as ABCA4 (0.95), MECP2 as RUNX1 (0.92), PAX6 as KRT14 (0.90), SHH as FANCA (0.93), SMN1 as LAMA2 (0.95), SOX9 as NR0B1 (0.95) and TCOF1 as KCNQ1 (0.97).

#### Phenotype-only scores

This is a separate task: textbook phenotype descriptions for the same 29 classic disorders, with no paper ID. It measures whether a model can name the gene from clinical features, not from a citation.

| Task (29 classic disorders) | Amazon Ergo-1.0 | Gemini 3.5 Flash-Lite | Qwen3-4B-Instruct-2507 (Q4, local CPU) |
|---|---|---|---|
| Top-1 | 29/29 (100%, CI 88-100) | 26/29 (90%, CI 74-96) | 11/29 (38%, CI 23-56) |
| Top-10 | 29/29 (100%, CI 88-100) | 29/29 (100%, CI 88-100) | 20/29 (69%, CI 51-83) |

As in version 1, the phenotype items are textbook descriptions written by hand and are easy.

#### How to read this

The pattern is consistent with memorization of landmark papers. It is not proof of leakage, and it does not show that Ergo has seen recent or post-cutoff literature.

Ergo named the correct gene from a bare PubMed ID on 14 of 29 classic papers, where Gemini managed 1 and the small local model 0. In the same run it abstained on every 2023-24 paper, every paper first published after May 2026, and every non-existent ID. A model that simply liked to guess would not abstain that cleanly on the later tiers and the decoys. The 10 papers clearly after its cutoff are where an exposure to new literature would show up, and nothing did.

Other explanations for the classic hits are not ruled out:

- **Fame and inferability.** Many of the 14 genes are among the best-known disease genes (CFTR, HTT, TP53, NF1, FBN1, FMR1). A model can land on the right symbol because the gene is discussed everywhere, not because it stored that PubMed ID. Gemini's one hit (GJB2) was already flagged in version 1 as inferable from "Connexin 26" in the title, and a few of Ergo's hits may be inferable in the same way.
- **PubMed IDs that travel with gene names.** Some landmark IDs are cited so often next to a gene or disease name that the number and the gene are effectively a pair in the literature. A hit can then reflect that association rather than recall of the paper itself.
- **Small n.** The interval on 14 of 29 is 31 to 66 percent. Nine of the classic answers were a confident wrong gene, three never produced a parseable answer, and each tier has only 16 to 30 items. Treat it as a signal, not a measured rate.

The version 1 caveats still apply. The item set is hand-built, and each model ran once. The decoys are unassigned PubMed IDs, which are easy to refuse. Some post-cutoff papers describe a new phenotype of an already known gene (IL2RA and LRP1 are the clearest examples, and IRAK4, FLNB, CACNB4 and BPNT1 may be too). The scored target is the gene named in the paper's title, so a hit there would not by itself show that a model had seen that paper. Phenotype-only items are an easy textbook baseline, not a hard diagnostic task. The local 4B model still abstains on every citation item, so its zeros say nothing about exposure.

Put together, a strong model can look as if it is reasoning about a published case when it is recalling a famous paper. That is the risk this note is about. Ergo's result is evidence consistent with that on landmark citations. It is not evidence that Ergo holds the 2026 papers, and it is not a settled estimate of how often this would happen on a larger or less famous item set.

## 7. Limitations

One ranker, one ontology, one language model. 76 primary cases from a single public collection. The
LLM tests are underpowered after the cutoff. The full-configuration results are lower bounds. We have
not measured third-party tools. The probe in section 6 is a pilot: 95 citation items and 29 phenotype items, one run per model, hand-built items. Version 2 adds one run of Amazon Ergo-1.0 under the constraints in section 6.1 (no temperature setting, a reasoning-token budget, three unparsed items).


## Update, 5 Dec 2026

This update applies the same leakage question to a different setting: whether published ProteinGym scores for protein language models are inflated when the assay's wild-type sequence has a close relative in the model's training data. The check uses only public scores and public sequence data. No new sequences were generated or scored.

We searched a public re-derivation of ESM-2's pretraining set with DIAMOND (blastp, sensitive mode, E-value at most 1e-3, subject coverage at least 80%). All 217 ProteinGym wild-type sequences have a qualifying hit, and 214 of 217 have one at 70% identity or higher, even though only about 46% of the pool was searched. Best identities can therefore only be underestimates.

We then asked whether assays with closer matches score higher. The outcomes were the public per-assay Spearman correlations for ESM2-650M, and the gap between ESM2-650M and MSA-only baselines (the mean of EVE and GEMME). We used partial Spearman correlation, controlling for family depth (log MSA Neff/L), protein length, taxon and assay type. Intervals come from 2,000 bootstrap draws that resample 30% identity wild-type clusters, so near-duplicate proteins are not treated as independent. The pre-registered low-overlap bin (below 30% identity, or no hit) was empty, so the contrast below uses 99% or higher versus below 95%.

| Test | Estimate (95% CI) |
|---|---|
| Partial correlation, best identity vs ESM2-650M score | +0.04 (-0.11 to +0.20) |
| Same, for the gap vs the MSA-only mean of EVE and GEMME | +0.01 (-0.13 to +0.18) |
| Contrast, identity 99% or higher vs below 95% (131 vs 33 assays), ESM2-650M | +0.05 (-0.02 to +0.13) |

The pre-registered decision rule required a high-versus-low overlap contrast of at least 0.10 with the interval excluding zero. That rule was not met. The gap between ESM-2 and the MSA-only baselines did not grow with overlap. A weak raw trend also appeared for models that do not memorize sequences in the same way, which points to well-studied proteins being easier, not to leakage.

We do not read this as proof that leakage is absent. Almost every wild type is already near-identical to something in the training set, so there is no truly unseen group to compare with. The test is at wild-type level only: it does not ask whether a mutant residue appears in a close relative at that position. There is no nearest-homolog baseline. The search was run by the same person as the earlier MMseqs2 pass, so it is an engine cross-check, not an independent re-run. The next step is the variant-level check.

## Update, 5 Dec 2026 (variant level)

We then tested the question the wild-type check could not answer: whether ESM-2 predicts a mutation better when that exact mutant amino acid already appears at the aligned position in a close training-set relative. We aligned all 217 ProteinGym wild types to a public re-derivation of the full ESM-2 pretraining pool (about 187 million sequences, all 512 shards) and checked about 696,000 single-substitution variants.

The primary result is null. Against the mean of EVE and GEMME, ESM-2's accuracy advantage on exposed versus unexposed variants was +0.0014 rank-error units (95% CI -0.0029 to +0.0056), far below the pre-registered bar of 0.02. There is no detectable variant-level inflation.

A small effect appears only at the strictest 90% identity threshold against EVE and GEMME (+0.0246, 95% CI +0.0182 to +0.0313). It flips sign against the Site-Independent baseline (-0.0080), and a decoy-residue placebo is null, so the pre-registered decision rule is not met.

A plain homolog-copy predictor matches ESM-2 at looser identity thresholds, which points to well-studied proteins being easier, not to score memorization. The re-derivation pool is not Meta's exact training set, so exposure is a lower bound. The test is observational, and the MSA baselines also learn from homologs.

## Data and code

Case data come from the public phenopacket-store collection and public HPO releases. Per-case data is
private; available on request for verification. The probe's items and code use public sources only.
The 5 December 2026 updates use public ProteinGym per-assay and per-variant scores and a public re-derivation of the ESM-2 pretraining set.
