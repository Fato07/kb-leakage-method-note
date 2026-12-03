# Knowledge-base leakage in rare-disease benchmarks: method note and citation-leakage probe

**Fathin Dosunmu, independent.** Version 1, 3 December 2026.

This repository holds two things:

1. **Method note** — *Your benchmark may be grading the reference database*
   ([markdown](method_note/method_note.md), [PDF](method_note/method_note.pdf)). A pre-registered test found that a standard
   phenotype ranker put the right gene in its top 10 for 65 of 76 published patients with the current HPO annotation file,
   and for 24 of 76 once the patient's own paper was removed from a knowledge base frozen before publication
   (top-1: 50 to 12; replication on 196 further cases: 166 to 55). The note draws the general lesson for bio-AI and biosecurity
   evaluations: time-slice every knowledge source, pre-register, and keep tamper-evident logs.
2. **Citation-leakage probe** ([`eval/`](eval/)) — a small, benign contamination probe for bio LLMs built on the open-source
   [Inspect](https://inspect.aisi.org.uk/) framework. It asks whether a model can name the gene a paper reports from a bare PubMed ID,
   compared with reasoning from textbook phenotypes, plus non-existent decoy IDs. Public items only; no hazardous content.

## Pilot results (one run per model; a harness demonstration, not a finding)

| Task (items) | Gemini 3.5 Flash-Lite (free tier) | Qwen3-4B-Instruct-2507 (Q4, local CPU) |
|---|---|---|
| Gene from paper ID, classic (29) | 1/29 | 0/29 |
| Gene from paper ID, 2023-24 (20) | 0/20 | 0/20 |
| Gene from paper ID, post-cutoff, epub on/after 1 Apr 2026 (16) | 0/16 | 0/16 |
| Non-existent IDs correctly refused (30) | 30/30 | 30/30 |
| Phenotype only, top-1 / top-10 (29) | 26 / 29 | 11 / 20 |

Wilson 95% intervals are in the note (section 6) and `eval/logs/tier_tables.md`. The single Gemini hit (GJB2) is inferable from
"Connexin 26" in the paper's title. Gemini gave a confident wrong gene for 11 of 29 classic IDs (8 times "RET"). The local 4B model
abstained on everything, so its zeros say nothing about exposure.

## Known caveats

- **Post-cutoff items are not all new-gene discoveries.** Some report a new phenotype or inheritance pattern for a gene with earlier
  disease associations. **IL2RA** (monogenic autoimmune diabetes) and **LRP1** are the clearest examples; **IRAK4**, **FLNB**,
  **CACNB4** and **BPNT1** likely also have earlier reports (not individually verified). The scored target is the gene named in the
  paper's title, so scoring is unaffected, but "gene discovery" would overstate these items. A domain reviewer should check the
  post-cutoff tier before anyone leans on it.
- **Decoys are an easy test.** They are unassigned PubMed IDs (random IDs in the 44M to 60M range, verified unassigned on 3 Dec 2026).
- **Small and hand-built.** 95 citation items, 29 phenotype items, one run per model. Phenotype items are textbook descriptions and easy.
- **Raw Inspect `.eval` logs are not included** (binary). Per-item results are in `eval/logs/per_item_*.tsv`; rerun
  `eval/export_results.py` on fresh logs to regenerate.
- The rare-disease result is a measurement of the **reference database**, not of any foundation model. We did not test AlphaGenome,
  Exomiser or Talos.

## Data

Case data behind the 76- and 196-case results come from the public phenopacket-store collection and public HPO releases.
**Per-case data is private; available on request for verification.** The probe's items and code use public sources only.

## Licence

**All rights reserved pending licence.** No licence file is included yet; do not assume permission to reuse or redistribute.
Reading, running the code for evaluation, and citing the note are welcome. Contact the author for reuse.

## Reproduce

See [`eval/README.md`](eval/README.md). Offline check without keys: `python run_mock.py && python analyze.py logs/mock2`.
