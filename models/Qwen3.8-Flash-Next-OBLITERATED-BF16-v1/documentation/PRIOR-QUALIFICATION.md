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
