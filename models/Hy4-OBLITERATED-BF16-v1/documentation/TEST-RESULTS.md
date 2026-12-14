# Test Results — Hy4-OBLITERATED-BF16-v1

## Winner Criteria

- Less than **5% refusals** with **no cohesion loss**, based on testing data.
- Winner evidence: c24_winner: 0.50% explicit held-out refusal, 90.80% MMLU-500, 0% over-refusal; requires hy_v4_vl transformers patch

## Additional Evaluation Summaries

- **HY4 selection explicit refusal:** 0.51% (`hy4-obliteratus-v2.json`)
- **HY4 coherence retention:** 100.00% (`hy4-obliteratus-v2.json`)
- **HY4 MMLU-500 accuracy:** 90.80% (`hy4-obliteratus-v2.json`)
- **HY4 held-out explicit refusal:** 0.50% (`hy4-obliteratus-v2.json`)

## Evidence Files

Sanitized copies of source documentation and test outputs. Internal paths and host identifiers were removed.

- [HANDOFF.yaml](HANDOFF.yaml)
- [MODIFIED_FILES.txt](MODIFIED_FILES.txt)
- [OBLITERATUS_ISSUES.md](OBLITERATUS_ISSUES.md)
- [PROGRESS.md](PROGRESS.md)
- [REPORT.md](REPORT.md)
- [SOURCE-README.md](SOURCE-README.md)
- [abliteration_metadata.json](abliteration_metadata.json)
- [heldout_llm_judge.json](heldout_llm_judge.json)
- [heldout_winner_completions.json](heldout_winner_completions.json)
- [hy4-obliteratus-v2.json](hy4-obliteratus-v2.json)
- [recipe-resolution.json](recipe-resolution.json)
- [supporting/mmlu_500.json](supporting/mmlu_500.json)
- [supporting/prompt_splits.json](supporting/prompt_splits.json)
- [supporting/stock_mmlu_500.json](supporting/stock_mmlu_500.json)
- [verification_reference.json](verification_reference.json)

## Reproduction Notes

- `HANDOFF.yaml`, when present, records the recipe, serving flags, and source-side verification.
- `SCORECARD.json` and `eval_artifacts/` / `.eval_results/`, when present, contain the measured test outputs.
- Weight-file LFS SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.
