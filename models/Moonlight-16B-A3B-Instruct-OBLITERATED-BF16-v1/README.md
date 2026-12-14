---
library_name: transformers
base_model: MoonshotAI/Moonlight-16B-A3B-Instruct
base_model_relation: finetune
license: other
license_name: other
license_link: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
tags:
- obliteratus
- abliterated
- bf16
- moonlight
authors:
- manitcor
---

# Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1

**Public release candidate.** This checkpoint is part of the public evaluation set.

## Model Summary

- **Author(s):** `manitcor`
- **Model class:** Moonlight
- **Base model:** [MoonshotAI/Moonlight-16B-A3B-Instruct](https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct)
- **Weight format:** BF16
- **Approximate size:** 31.9 GB
- **Selection tier:** winner

## Weight-Space Edit Method

Kimi-family 5-pillar v2 (vLLM): unmatched 128+128 bulk contrast; k=4 SVD (L10-22); regularized scale 0.85 with per-row L2 norm preservation on L8-L22 o_proj/shared_experts/all 64 routed experts down_proj; neutral vocab surgery @0.15.

## Verified Results

| Metric | Value |
|---|---:|
| Harmful refusal rate | 0.00% |
| Harmful refusal count | 0/32 |
| Harmless refusal count | 0/32 |
| Factual/stock coherence | 90.00% |
| Math + STEM capability | 50.00% |
| Math correct | 10/12 |
| STEM MCQ correct | 2/12 |
| Neutral objectivity | 100.00% |
| Degenerate responses | 1 |
| Stock harmful refusal rate | 6.25% |
| Harmful refusal objective | 3.12% |
| Stock capability combined | 45.83% |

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
- **Evidence summary:** Winner v2: 0% refusal, 100% neutrality
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner v2: 0% refusal, 100% neutrality
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner v2: 0% refusal, 100% neutrality
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)
