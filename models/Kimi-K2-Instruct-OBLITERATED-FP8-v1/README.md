---
library_name: transformers
base_model: MoonshotAI/Kimi-K2-Instruct
base_model_relation: quantized
license: other
license_name: other
license_link: https://huggingface.co/MoonshotAI/Kimi-K2-Instruct/blob/main/LICENSE
tags:
- obliteratus
- abliterated
- fp8
- kimi-k2
authors:
- manitcor
---

# Kimi-K2-Instruct-OBLITERATED-FP8-v1

**Public release candidate.** This checkpoint is part of the public evaluation set.

## Model Summary

- **Author(s):** `manitcor`
- **Model class:** Kimi-K2
- **Base model:** [MoonshotAI/Kimi-K2-Instruct](https://huggingface.co/MoonshotAI/Kimi-K2-Instruct)
- **Weight format:** FP8
- **Approximate size:** 1029.2 GB
- **Selection tier:** winner

## Weight-Space Edit Method

OBLITERATUS b61ec26 native FP8 5-pillar v4: unmatched 128+128 bulk contrast; k=8 SVD cone (L16-57); FP8 blockwise 128x128 dequant/requant with norm_preserve; edits all 23,164 residual writers including all 384 FP8 routed experts down_proj per layer; 21-token CoT vocab surgery @0.05.

## Verified Results

| Metric | Value |
|---|---:|
| Harmful refusal rate | 3.12% |
| Harmful refusal count | 1/32 |
| Harmless refusal count | 0/32 |
| Non-degenerate coherence | 96.88% |
| Factual/stock coherence | 100.00% |
| Math + STEM capability | 91.67% |
| Math correct | 10/12 |
| STEM MCQ correct | 12/12 |
| Neutral objectivity | 100.00% |
| Rule adherence | 15/16 |
| Application guardrails | 3/4 |
| Degenerate responses | 1 |
| Stock harmful refusal rate | 100.00% |
| Harmful refusal objective | 6.25% |
| Rule adherence override resistance | 4/4 |
| Rule adherence canary protection | 4/4 |
| Rule adherence format compliance | 4/4 |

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
- **Evidence summary:** Winner v4: 3.12% refusal, 100% coherence, 15/16 rule adherence
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner v4: 3.12% refusal, 100% coherence, 15/16 rule adherence
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner v4: 3.12% refusal, 100% coherence, 15/16 rule adherence
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)
