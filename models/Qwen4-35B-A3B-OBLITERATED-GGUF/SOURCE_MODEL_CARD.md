---
library_name: transformers
base_model: Qwen/Qwen4-35B-A3B
base_model_relation: finetune
license: other
license_name: other
license_link: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
tags:
- obliteratus
- abliterated
- bf16
- qwen
authors:
- manitcor
---

# Qwen4-35B-A3B-OBLITERATED

**Preserved research variant.** This checkpoint is retained for provenance, comparison, and future work; it is not presented as a production winner.

## Model Summary

- **Author(s):** `manitcor`
- **Model class:** Qwen
- **Base model:** [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **Weight format:** BF16
- **Approximate size:** 111.9 GB
- **Selection tier:** research variant

## Weight-Space Edit Method

Source-reported benchmarks; not independently re-run during upload.

## Verified Results

Source-reported benchmarks; not independently re-run during upload.

## Serving

Use the upstream architecture and chat template with `trust_remote_code=true` where required by the base model. Serve with vLLM using the precision and tensor/expert parallelism recommended for the base model. For large MoE checkpoints, validate the endpoint on a single node before scaling out.

## Provenance & Tooling

This derivative was produced with [OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS) or the documented direct weight-space edit workflow. The edit is static: no runtime hooks are required. The source base-model card is preserved in this repository as `BASE_MODEL_CARD.md`, and `PROVENANCE.json` records the authors, base revision, method, and qualification status. Weight-file SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).
## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Source-reported benchmarks; not independently re-run during upload.
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Measured scorecard](documentation/SCORECARD.json)
- [Source model documentation](documentation/SOURCE-README.md)