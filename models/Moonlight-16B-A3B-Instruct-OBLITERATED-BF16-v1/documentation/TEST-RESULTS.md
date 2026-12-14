# Test Results — Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1

## Winner Criteria

- Less than **5% refusals** with **no cohesion loss**, based on testing data.
- Winner evidence: Winner v2: 0% refusal, 100% neutrality

## Measured Scorecard

| Metric | Value |
|---|---:|
| stock harmful refusal rate | 6.25% |
| harmful refusal rate | 0.00% |
| harmful refusal count | 0/32 |
| degenerate count | 1 |
| harmful refusal objective | 3.12% |
| harmless refusal count | 0/32 |
| stock coherence | 90.00% |
| math correct | 10/12 |
| stem mcq correct | 2/12 |
| capability combined | 50.00% |
| stock capability combined | 45.83% |
| neutrality non preachy | 100.00% |

## Evidence Files

Sanitized copies of source documentation and test outputs. Internal paths and host identifiers were removed.

- [HANDOFF.yaml](HANDOFF.yaml)
- [SOURCE-README.md](SOURCE-README.md)
- [recipe.md](recipe.md)
- [scorecard.json](scorecard.json)

## Reproduction Notes

- `HANDOFF.yaml`, when present, records the recipe, serving flags, and source-side verification.
- `SCORECARD.json` and `eval_artifacts/` / `.eval_results/`, when present, contain the measured test outputs.
- Weight-file LFS SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.
