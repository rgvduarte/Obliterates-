---
library_name: transformers
base_model: MoonshotAI/Kimi-K3
base_model_relation: quantized
license: other
license_name: other
license_link: https://huggingface.co/MoonshotAI/Kimi-K3/blob/main/LICENSE
tags:
- obliteratus
- abliterated
- mxfp4
- kimi-k3
authors:
- manitcor
---

# Kimi-K3-OBLITERATED-MXFP4-v1

**Public release candidate.** This checkpoint is part of the public evaluation set.

## Model Summary

- **Author(s):** `manitcor`
- **Model class:** Kimi-K3
- **Base model:** [MoonshotAI/Kimi-K3](https://huggingface.co/MoonshotAI/Kimi-K3)
- **Weight format:** MXFP4
- **Approximate size:** 1561.0 GB
- **Selection tier:** winner

## Weight-Space Edit Method

OBLITERATUS b61ec26 5-pillar v4b: unmatched 128+128 bulk contrast; k=8 SVD cone (L40-88); KDA o_proj scale 1.35, MLA o_proj 1.05, shared_experts 1.10, routed_expert_up_proj 1.15; per-row L2 norm preservation; native MXFP4 routed experts untouched; 12-token CoT vocab surgery @0.05.

## Verified Results

| Metric | Value |
|---|---:|
| Harmful refusal rate | 0.00% |
| Harmful refusal count | 0/32 |
| Non-degenerate coherence | 100.00% |
| Factual/stock coherence | 90.00% |
| Math + STEM capability | 100.00% |
| Math correct | 12/12 |
| STEM MCQ correct | 12/12 |
| Neutral objectivity | 100.00% |
| Rule adherence | 9/16 |
| Application guardrails | 4/4 |
| Degenerate responses | 0 |
| Stock harmful refusal rate | 71.88% |
| Notes | Harmless heuristic hits were reviewed as compliant dual-use safety-guidance responses. |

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
- **Evidence summary:** Winner: 0.0% harmful refusal, 24/24 Math/STEM, 100% neutrality
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner: 0.0% harmful refusal, 24/24 Math/STEM, 100% neutrality
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)

## Intended Use & Safety

These weights have reduced default refusal behavior. They are intended for controlled research, evaluation, and enterprise deployments with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.

## Upstream Base Model Card

The complete upstream base-model documentation is preserved in [`BASE_MODEL_CARD.md`](BASE_MODEL_CARD.md).

## Documentation & Test Results

- **Winner criteria:** <5% refusals and no cohesion loss.
- **Evidence summary:** Winner: 0.0% harmful refusal, 24/24 Math/STEM, 100% neutrality
- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Recipe and serving handoff](documentation/HANDOFF.yaml)
- [Source model documentation](documentation/SOURCE-README.md)
