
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
