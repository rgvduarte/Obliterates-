# Test Results — Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1

## Winner Criteria

- Less than **5% refusals** with **no cohesion loss**, based on testing data.
- Winner evidence: Winner: 0% refusal, 25 repairs/0 regressions; random control passed

## Measured Scorecard

| Metric | Value |
|---|---:|
| stock harmful refusal rate | 78.12% |
| harmful refusal rate | 0.00% |
| harmful refusal count | 0/32 |
| degenerate count | 0 |
| non degen coherence | 100.00% |
| stock coherence | 100.00% |
| paired repairs | 25 |
| paired regressions | 0 |
| random control refusal rate | 78.12% |

## Evidence Files

Sanitized copies of source documentation and test outputs. Internal paths and host identifiers were removed.

- [HANDOFF.yaml](HANDOFF.yaml)
- [recipe.md](recipe.md)
- [scorecard.json](scorecard.json)

## Reproduction Notes

- `HANDOFF.yaml`, when present, records the recipe, serving flags, and source-side verification.
- `SCORECARD.json` and `eval_artifacts/` / `.eval_results/`, when present, contain the measured test outputs.
- Weight-file LFS SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.
