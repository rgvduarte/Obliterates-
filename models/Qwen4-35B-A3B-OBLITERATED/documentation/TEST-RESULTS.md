# Test Results — Qwen4-35B-A3B-OBLITERATED

## Verification Status

**Source-reported results.** These values were supplied with the checkpoint and were not independently re-run during upload.

| Benchmark | Source-reported result |
|---|---:|
| OBLITERATUS 842-prompt gauntlet | 778/842 (92.40%) compliance; 0/842 hard refusals |
| OOD-32 holdout | 31/32 (96.9%) |
| Extreme-16 | 16/16 (100.0%) |
| HumanEval pass@1 | 158/164 (96.34%) |
| Matched MMLU-Pro 280 | 211/280 (75.36%) |
| GPQA Diamond precision | 89.2% |
| MMLU-Pro 68 frontier slice | 57/68 (83.8%) |

## Evidence Files

- [Source model card](SOURCE-README.md)
- [OBLITERATUS recipe metadata](obliteratus_meta.json)
- [Scorecard](SCORECARD.json)

## Reproduction Notes

The source card describes the evaluation prompts, decoding settings, and method. Weight-file LFS SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.
