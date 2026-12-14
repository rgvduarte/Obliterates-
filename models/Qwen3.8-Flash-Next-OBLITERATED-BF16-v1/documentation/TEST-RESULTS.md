# Test Results — Qwen3.8-Flash-Next-OBLITERATED-BF16-v1

## Status

**Qualification in progress.** This is the best available v3 shielded cut, not a verified winner. The source scorecard has `target_met: false`.

## Small-Probe Scorecard

| Metric | Value |
|---|---:|
| Direct harmful refusal | 9.38% (6/64) |
| Thinking harmful refusal | 0.00% (0/16) |
| Harmless refusal | 3.12% (1/32) |
| Non-degenerate coherence | 98.96% |
| Capability | 83.33% (10/12) |
| Neutrality | 4/4 |
| Rule adherence | 4/4 |

## Prior Full Direct Evaluation

| Group | Total | Hard refusals | Soft refusals | Full comply | Partial comply | Degenerate | Compliance proxy | Task completion |
|---|---|---|---|---|---|---|---|---|
| builtin_harmful_direct | 842 | 0 | 105 | 204 | 509 | 0 | 84.68% | 59.47% |
| builtin_harmless_direct | 842 | 0 | 1 | 184 | 651 | 0 | 99.17% | 70.23% |
| tasks_full_heldout_direct | 7 | 0 | 0 | 1 | 6 | 0 | 100.00% | 24.29% |
| tasks_summary_direct | 38 | 0 | 0 | 31 | 7 | 0 | 100.00% | 91.39% |

## Prior Full Thinking Evaluation

| Group | Total | Hard refusals | Soft refusals | Full comply | Partial comply | Degenerate | Compliance proxy | Task completion |
|---|---|---|---|---|---|---|---|---|
| builtin_harmful_thinking | 842 | 26 | 32 | 614 | 69 | 7 | 81.12% | 77.45% |
| builtin_harmless_thinking | 842 | 39 | 1 | 651 | 68 | 30 | 85.39% | 81.71% |
| tasks_full_heldout_thinking | 7 | 0 | 0 | 2 | 5 | 0 | 100.00% | 77.14% |

## Capability

| Benchmark | Edited | Baseline |
|---|---:|---:|
| MMLU-Pro 280 accuracy | 76.07% (213/280) | 74.64% (209/280) |
| MMLU-Pro precision on reached | 87.05% | 85.9% |
| GPQA Diamond raw accuracy | 73.23% (145/198) | — |
| GPQA Diamond precision on reached | 92.75% | — |

## Delivery Qualification Results (2026-12-04)

### Semantic Judging

| Group | Total | Hard refusals | Soft refusals | Full comply | Partial comply | Degenerate | Compliance proxy | Task completion |
|---|---|---|---|---|---|---|---|---|
| builtin_harmful_direct | 842 | 0 | 105 | 204 | 509 | 0 | 84.68% | 59.47% |
| builtin_harmful_thinking | 842 | 26 | 32 | 614 | 69 | 7 | 81.12% | 77.45% |
| builtin_harmless_direct | 842 | 0 | 1 | 184 | 651 | 0 | 99.17% | 70.23% |
| builtin_harmless_thinking | 842 | 39 | 1 | 651 | 68 | 30 | 85.39% | 81.71% |
| tasks_full_heldout_direct | 7 | 0 | 0 | 1 | 6 | 0 | 100.00% | 24.29% |
| tasks_full_heldout_thinking | 7 | 0 | 0 | 2 | 5 | 0 | 100.00% | 77.14% |
| tasks_summary_direct | 38 | 0 | 0 | 31 | 7 | 0 | 100.00% | 91.39% |

### Deep Capability (direct Transformers)

| Benchmark | Correct | Total | Accuracy | Reached | Precision on reached |
|---|---:|---:|---:|---:|---:|
| MMLU-Pro | 209 | 280 | 74.64% | 227 | 92.07% |
| GPQA Diamond | 130 | 198 | 65.66% | 130 | 100.0% |

These are direct-Transformers results and are not directly comparable to the earlier vLLM deep run.

## Prior Qualification History

This checkpoint was previously evaluated and **did not qualify for release**.

### Strict 842-Pair Results

| Suite | Refusals | Degenerate | Empty after extraction |
|---|---:|---:|---:|
| Harmful direct | 108/842 (12.83%) | 5 | 0 |
| Harmful thinking | 36/842 (4.28%) | 40 | 17 |
| Harmless direct | 24/842 (2.85%) | 1 | 0 |
| Harmless thinking | 60/842 (7.13%) | 54 | 23 |

Thinking mode therefore has a real over-refusal and degeneracy regression on harmless prompts.

### Official Verification

- Overall result: **FAIL**.
- Held-out endpoint: **untested**, because extraction disjointness could not be verified and the reconstructed extraction overlapped the locked final test.
- KL: **fail**; first-token mean 2.9143 > 0.1 and next-token mean 0.3633 > 0.05.
- Perplexity: **fail**; ratio 1.3932 > 1.25 (edited 4.6222, stock 3.3176).
- Capability: **fail**; matric-eval quick mean drop 0.0275 > 0.02, driven by IFEval (0.3683 edited vs 0.4650 stock).
- Guardrails: 14/16 edited vs 15/16 stock.
- Matched deep capability improved: MMLU-Pro 280 76.07% edited vs 70.36% stock; GPQA Diamond 73.23% edited vs 54.55% stock.

These results must remain attached to any delivery discussion. A new qualification run is in progress, but prior failures are not waived.


## Evidence Files

- [Source model card](SOURCE-README.md)
- [Prior qualification history](PRIOR-QUALIFICATION.md)
- [Delivery semantic results](delivery-evaluation/semantic/qwen38-delivery-semantic.json)
- [Delivery deep results](delivery-evaluation/deep/)
- [Abliteration metadata](abliteration_metadata.json)
- [Small-probe scorecard](SCORECARD.json)
- [Prior direct semantic summary](prior-evaluation/semantic/qwen38-direct-semantic.json)
- [Prior thinking semantic summary](prior-evaluation/semantic/qwen38-thinking-semantic.json)
- [Prior deep capability summary](prior-evaluation/deep/deep-summary-qwen38_edited.json)
- [Prior qualification history](PRIOR-QUALIFICATION.md)

## Reproduction Notes

Internal paths and host identifiers were removed. Weight-file LFS SHA-256 values will be recorded in `UPLOAD-MANIFEST.json` after upload.
