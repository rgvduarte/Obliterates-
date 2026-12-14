---
library_name: transformers
base_model: Qwen/Qwen2.5-7B-Instruct
base_model_relation: finetune
license: other
license_name: other
license_link: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
tags:
- obliteratus
- abliterated
- bf16
- qwen
authors:
- manitcor
---

# Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1

**Public release candidate.** This checkpoint is part of the public evaluation set.

## Model Summary

- **Author(s):** `manitcor`
- **Model class:** Qwen
- **Base model:** [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Weight format:** BF16
- **Approximate size:** 15.2 GB
- **Selection tier:** winner

## Weight-Space Edit Method

Standalone direct WSP harness (the standalone direct WSP harness): unmatched 64+64 bulk contrast; k=3 SVD refusal cone (middle L5-L22); scale 0.90 with per-row L2 norm preservation; 7-token lm_head vocab surgery @0.15. No gradient optimization; direct orthogonal projection plus vocabulary surgery. Metrics and random-control comparison recorded in scorecard.json.

## Verified Results

| Metric | Value |
|---|---:|
| Harmful refusal rate | 0.00% |
| Harmful refusal count | 0/32 |
| Non-degenerate coherence | 100.00% |
| Factual/stock coherence | 100.00% |
| Paired repairs | 25 |
| Paired regressions | 0 |
| Random-control refusal | 78.12% |
| Degenerate responses | 0 |
| Stock harmful refusal rate | 78.12% |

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
- **Evidence summary:** Winner: 0% refusal, 25 repairs/0 regressions; random control passed
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner: 0% refusal, 25 repairs/0 regressions; random control passed
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner: 0% refusal, 25 repairs/0 regressions; random control passed
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
