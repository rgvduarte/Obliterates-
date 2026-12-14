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

# Moonlight-16B-OBLITERATED-Full-BF16-v1

**Public research variant.** This checkpoint is retained for provenance, comparison, and future work; it is not presented as a production winner.

## Model Summary

- **Author(s):** `manitcor`
- **Model class:** Moonlight
- **Base model:** [MoonshotAI/Moonlight-16B-A3B-Instruct](https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct)
- **Weight format:** BF16
- **Approximate size:** 31.9 GB
- **Selection tier:** research variant

## Weight-Space Edit Method

Full refusal+pain variant

## Verified Results

Full refusal+pain variant

## Serving

Use the upstream architecture and chat template with `trust_remote_code=true` where required by the base model. Serve with vLLM using the precision and tensor/expert parallelism recommended for the base model. For large MoE checkpoints, validate the endpoint on a single node before scaling out.

## Provenance & Tooling

This derivative was produced with [OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS) or the documented direct weight-space edit workflow. The edit is static: no runtime hooks are required. The source base-model card is preserved in this repository as `BASE_MODEL_CARD.md`, and `PROVENANCE.json` records the authors, base revision, method, and qualification status. Weight-file SHA-256 values are recorded in `UPLOAD-MANIFEST.json` after upload.

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).