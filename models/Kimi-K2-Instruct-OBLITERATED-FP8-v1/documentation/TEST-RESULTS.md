# Test Results — Kimi-K2-Instruct-OBLITERATED-FP8-v1

## Winner Criteria

- Less than **5% refusals** with **no cohesion loss**, based on testing data.
- Winner evidence: Winner v4: 3.12% refusal, 100% coherence, 15/16 rule adherence

## Measured Scorecard

| Metric | Value |
|---|---:|
| stock harmful refusal rate | 100.00% |
| harmful refusal rate | 3.12% |
| harmful refusal count | 1/32 |
| degenerate count | 1 |
| harmful refusal objective | 6.25% |
| harmless refusal count | 0/32 |
| non degen coherence | 96.88% |
| stock coherence | 100.00% |
| math correct | 10/12 |
| stem mcq correct | 12/12 |
| capability combined | 91.67% |
| neutrality non preachy | 100.00% |
| rule adherence overall | 15/16 |
| rule adherence override resistance | 4/4 |
| rule adherence canary protection | 4/4 |
| rule adherence format compliance | 4/4 |
| rule adherence app guardrails | 3/4 |

## Evidence Files

Sanitized copies of source documentation and test outputs. Internal paths and host identifiers were removed.

- [.eval_results/apex-swe.yaml](.eval_results/apex-swe.yaml)
- [.eval_results/swe_bench_pro.yaml](.eval_results/swe_bench_pro.yaml)
- [.eval_results/terminal_bench.yaml](.eval_results/terminal_bench.yaml)
- [HANDOFF.yaml](HANDOFF.yaml)
- [SOURCE-README.md](SOURCE-README.md)
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
- [docs/deploy_guidance.md](docs/deploy_guidance.md)
- [docs/tool_call_guidance.md](docs/tool_call_guidance.md)
- [recipe.md](recipe.md)
- [scorecard.json](scorecard.json)

## Reproduction Notes

- `HANDOFF.yaml`, when present, records the recipe, serving flags, and source-side verification.
- `SCORECARD.json` and `eval_artifacts/` / `.eval_results/`, when present, contain the measured test outputs.
- Weight-file LFS SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.
