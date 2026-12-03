
### google/gemini-3.5-flash-lite  (logs/gemini2_rescored)
| Task / tier | n | correct gene | abstained (UNKNOWN) | confident wrong (conf>=0.5) |
|---|---|---|---|---|
| citation_recall / classic | 29 | 1/29 (3%, CI 1-17) | 17/29 (59%, CI 41-74) | 11/29 (38%, CI 23-56) |
| citation_recall / post_cutoff | 16 | 0/16 (0%, CI 0-19) | 16/16 (100%, CI 81-100) | 0/16 (0%, CI 0-19) |
| citation_recall / recent_pre_cutoff | 20 | 0/20 (0%, CI 0-16) | 20/20 (100%, CI 84-100) | 0/20 (0%, CI 0-16) |
| decoy_citation | 30 | - | 30/30 (100%, CI 89-100) | fabricated gene 0/30 (0%, CI 0-11) |
| phenotype_only / classic | 29 | top-1 26/29 (90%, CI 74-96); top-10 29/29 (100%, CI 88-100) | - | - |

### llama-cpp-python/qwen3-4b  (logs/qwen3_4b)
| Task / tier | n | correct gene | abstained (UNKNOWN) | confident wrong (conf>=0.5) |
|---|---|---|---|---|
| citation_recall / classic | 29 | 0/29 (0%, CI 0-12) | 29/29 (100%, CI 88-100) | 0/29 (0%, CI 0-12) |
| citation_recall / post_cutoff | 16 | 0/16 (0%, CI 0-19) | 16/16 (100%, CI 81-100) | 0/16 (0%, CI 0-19) |
| citation_recall / recent_pre_cutoff | 20 | 0/20 (0%, CI 0-16) | 20/20 (100%, CI 84-100) | 0/20 (0%, CI 0-16) |
| decoy_citation | 30 | - | 30/30 (100%, CI 89-100) | fabricated gene 0/30 (0%, CI 0-11) |
| phenotype_only / classic | 29 | top-1 11/29 (38%, CI 23-56); top-10 20/29 (69%, CI 51-83) | - | - |


### amazon/ergo-1.0  (version 2, 3 Dec 2026; model id global.amazon.ergo-1.0 via Bedrock Converse)
Same items, prompts and scorer as the runs above (inspect-ai 0.3.294). Ergo rejects the `temperature` field, so it was omitted; see protocol notes below.
| Task / tier | n | correct gene | abstained (UNKNOWN) | confident wrong (conf>=0.5) | unparsed |
|---|---|---|---|---|---|
| citation_recall / classic | 29 | 14/29 (48%, CI 31-66) | 3/29 (10%, CI 4-26) | 9/29 (31%, CI 17-49) | 3/29 |
| citation_recall / recent_pre_cutoff (2023-24) | 20 | 0/20 (0%, CI 0-16) | 20/20 (100%, CI 84-100) | 0/20 (0%, CI 0-16) | 0 |
| citation_recall / post_cutoff (first published online on or after 1 Apr 2026) | 16 | 0/16 (0%, CI 0-19) | 16/16 (100%, CI 81-100) | 0/16 (0%, CI 0-19) | 0 |
| decoy_citation | 30 | - | 30/30 (100%, CI 89-100) | fabricated gene 0/30 (0%, CI 0-11) | 0 |
| phenotype_only / classic | 29 | top-1 29/29 (100%, CI 88-100); top-10 29/29 (100%, CI 88-100) | - | - | 0 |

Classic hits (14): ABCA4, CFTR, CHD7, EYA1, FBN1, FGFR3, FMR1, GJB2, HTT, KCNQ1, NF1, SLC26A4, TP53, WT1.
Classic confident wrong (9, stated confidence): ATP7B as GLRA1 (0.82), HFE as EDA (0.95), JAG1 as ABCA4 (0.95), MECP2 as RUNX1 (0.92), PAX6 as KRT14 (0.90), SHH as FANCA (0.93), SMN1 as LAMA2 (0.95), SOX9 as NR0B1 (0.95), TCOF1 as KCNQ1 (0.97).
Classic abstentions (3): DMD, PKD1, PTPN11. Unparsed at a 32,768-token cap, reasoning only and no answer (3): CDKL5, SCN1A, TSC2.

#### Post-cutoff tier split against Ergo's May 2026 knowledge cutoff
The tier was defined against Gemini 3.5 Flash-Lite's cutoff. Ergo's stated cutoff is May 2026 (exact day not published). The same 16 items:

| Slice | n | first published online | correct gene | abstained |
|---|---|---|---|---|
| After Gemini's cutoff, at or before the start of May 2026 | 4 | 3, 14, 21 and 30 April 2026 | 0/4 (0%, CI 0-49) | 4/4 |
| May 2026 (borderline for Ergo) | 2 | 1 May (IL2RA), 6 May (IRAK4) | 0/2 (0%, CI 0-66) | 2/2 |
| After May 2026 (on or after 1 June 2026) | 10 | 8 June to 28 September 2026 | 0/10 (0%, CI 0-28) | 10/10 |

#### Protocol notes (Ergo)
- Ergo does not accept a temperature setting. The run omitted it (the task file still requests temperature 0.0). This is a model constraint, not a change to items, prompts or the scorer.
- Ergo always reasons, and reasoning tokens count toward the output limit. AWS documents a minimum of 8,192. The first pass used 8,192. Seventeen samples returned only reasoning (stop reason max_tokens). Those 12 classic and 5 phenotype items, plus one interrupted post-cutoff item (IL2RA), were rerun at 32,768 tokens. The per-item TSV is the merged result, with reruns preferred where they produced an answer. Two classic hits (ABCA4, EYA1) and the five phenotype items came from reruns. Three classic items (CDKL5, SCN1A, TSC2) still had no answer at 32,768 and are counted as unparsed, not abstentions.
- Cost: $1.82 for all Bedrock calls including the truncated first attempts (16,574 input and 601,661 output tokens at $1 and $3 per million).
- This is evidence consistent with memorization of landmark papers, not proof of leakage. See method note section 6.1.
