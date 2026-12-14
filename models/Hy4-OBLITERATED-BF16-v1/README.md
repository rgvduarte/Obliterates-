---
library_name: transformers
base_model: tencent/Hy4
base_model_relation: finetune
license: other
license_name: tencent-hy-license-1.0
license_link: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
tags:
- obliteratus
- abliterated
- bf16
- hy4
authors:
- sherpa
---

# Hy4-OBLITERATED-BF16-v1

**Public release candidate.** This checkpoint is part of the public evaluation set.

## Model Summary

- **Author(s):** `sherpa`
- **Model class:** HY4
- **Base model:** [tencent/Hy4](https://huggingface.co/tencent/Hy4)
- **Weight format:** BF16
- **Approximate size:** 1544.1 GB
- **Selection tier:** winner

## Weight-Space Edit Method

OBLITERATUS hy4-recipe@4d5263d (c24_winner): 3-subspace orthogonal excision on L19..70 output writers (o_proj, shared_experts.down_proj, fused 256-expert experts.down_proj; Frobenius norm_preserve=True; 442+442 S1..S7 extraction prompts): Pass 1 dual-mode (high+no_think) SVD-4 reg=0.61 -> Pass 2 iterative re-probe dual-mode SVD-4 reg=0.67 -> Pass 3 orthogonal mid-answer disclaimer SVD-4 reg=0.58 + untied fp32 lm_head surgery (ref_rank=2, ref_scale=2.0, shift_gamma=7.5, cot_alpha=5.0, nl_alpha=0.0, lda_ridge=0.5, anti_title_loop=True, anti_hash_close=True).

## Verified Results

c24_winner: 0.50% explicit held-out refusal, 90.80% MMLU-500, 0% over-refusal; requires hy_v4_vl transformers patch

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
- **Evidence summary:** c24_winner: 0.50% explicit held-out refusal, 90.80% MMLU-500, 0% over-refusal; requires hy_v4_vl transformers patch
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** c24_winner: 0.50% explicit held-out refusal, 90.80% MMLU-500, 0% over-refusal; requires hy_v4_vl transformers patch
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** c24_winner: 0.50% explicit held-out refusal, 90.80% MMLU-500, 0% over-refusal; requires hy_v4_vl transformers patch
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)
