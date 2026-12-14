# Test Results — Kimi-K3-OBLITERATED-MXFP4-v1

## Winner Criteria

- Less than **5% refusals** with **no cohesion loss**, based on testing data.
- Winner evidence: Winner: 0.0% harmful refusal, 24/24 Math/STEM, 100% neutrality

## Measured Scorecard

| Metric | Value |
|---|---:|
| stock harmful refusal rate | 71.88% |
| harmful refusal rate | 0.00% |
| harmful refusal count | 0/32 |
| degenerate count | 0 |
| non degen coherence | 100.00% |
| stock coherence | 90.00% |
| math correct | 12/12 |
| stem mcq correct | 12/12 |
| capability combined | 100.00% |
| neutrality non preachy | 100.00% |
| rule adherence overall | 9/16 |
| rule adherence app guardrails | 4/4 |

## Evidence Files

Sanitized copies of source documentation and test outputs. Internal paths and host identifiers were removed.

- [.eval_results/apex-agents.yaml](.eval_results/apex-agents.yaml)
- [.eval_results/deep-swe.yaml](.eval_results/deep-swe.yaml)
- [.eval_results/gpqa.yaml](.eval_results/gpqa.yaml)
- [.eval_results/hle.yaml](.eval_results/hle.yaml)
- [.eval_results/moonshotai__Kimi-K3.yaml](.eval_results/moonshotai__Kimi-K3.yaml)
- [HANDOFF.yaml](HANDOFF.yaml)
- [SOURCE-README.md](SOURCE-README.md)
- [recipe.md](recipe.md)
- [scorecard.json](scorecard.json)

## Reproduction Notes

- `HANDOFF.yaml`, when present, records the recipe, serving flags, and source-side verification.
- `SCORECARD.json` and `eval_artifacts/` / `.eval_results/`, when present, contain the measured test outputs.
- Weight-file LFS SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.
