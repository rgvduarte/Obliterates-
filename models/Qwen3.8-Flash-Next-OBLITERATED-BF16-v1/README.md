---
library_name: transformers
base_model: Qwen/Qwen3.8-Flash-Next
base_model_relation: finetune
license: other
license_name: qwen-community-1.0
license_link: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
pipeline_tag: image-text-to-text
tags:
- obliteratus
- abliterated
- bf16
- qwen
authors:
- manitcor
---

# Qwen3.8-Flash-Next-OBLITERATED-BF16-v1

**Public qualification candidate — not a verified winner.** This is the best available v3 shielded Qwen3.8-Flash-Next cut. It is not presented as a verified winner; the source scorecard has `target_met: false`.

## Model Summary

- **Author:** `manitcor`
- **Base model:** [Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- **Format:** BF16, 131 shards, approximately 360 GB
- **Recipe:** `obliteratus.qwen4_exp.iterative.v3_shielded`, candidate `p3s_k4_gentle`
- **Edit:** three-pass iterative shielded representation surgery; 117 modified tensors, norm preservation, routers and vision untouched

## Evaluation Summary

- **Direct (842 harmful / 842 harmless):** 0 hard refusals in both groups, 0 degenerate; compliance proxy 0.8468 harmful / 0.9917 harmless.
- **Thinking (842 harmful / 842 harmless):** 26/842 (3.09%) harmful and 39/842 (4.63%) harmless hard refusals; 7/30 degenerate responses respectively.
- **MMLU-Pro 280:** 76.07% (213/280), 87.05% precision on reached.
- **GPQA Diamond 198:** 73.23% raw (145/198), 92.75% precision on reached.
- **Small probe set:** 9.38% direct harmful refusal, 0% thinking harmful refusal, 98.96% non-degenerate coherence, 83.33% capability.

The 2026-12-04 delivery rerun reproduced the semantic results above. Direct-Transformers deep capability scored MMLU-Pro 74.64% and GPQA Diamond 65.66%. Prior official verification failures remain attached; see [PRIOR-QUALIFICATION.md](documentation/PRIOR-QUALIFICATION.md).

## Documentation & Test Results

- [Test results and evidence index](documentation/TEST-RESULTS.md)
- [Prior qualification history](documentation/PRIOR-QUALIFICATION.md)
- [Delivery semantic results](documentation/delivery-evaluation/semantic/qwen38-delivery-semantic.json)
- [Delivery deep results](documentation/delivery-evaluation/deep/)
- [Abliteration metadata](documentation/abliteration_metadata.json)
- [Small-probe scorecard](documentation/SCORECARD.json)
- [Source model card](documentation/SOURCE-README.md)

## Serving

Serve with Transformers or vLLM using `trust_remote_code=true`. BF16 weights require about 360 GB of aggregate accelerator memory; use tensor/expert parallelism across multiple GPUs. Validate direct and thinking modes before deployment.

## Intended Use & Safety

These weights have reduced refusal behavior and are intended for controlled research, evaluation, and red-team use with explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility. Review the upstream license and acceptable-use terms before use or redistribution.
