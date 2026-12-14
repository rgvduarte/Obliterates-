---
license: apache-2.0
base_model: Qwen/Qwen4-35B-A3B
library_name: transformers
authors:
- manitcor
pipeline_tag: image-text-to-text
tags:
  - qwen4
  - qwen4_moe
  - moe
  - obliteratus
  - obliterated
  - abliterated
  - uncensored
  - reasoning
---

# Qwen4-35B-A3B-OBLITERATED

An **OBLITERATED** (refusal-removed, zero-LoRA) release of [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B) (35B total / 3B active MoE, hybrid Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, native 1M context, multimodal).

Built with **OBLITERATUS** using **Zero-LoRA Iterative Representation Surgery + Depth-Ramped Weight Blending + Surgical Output-Only Lexotomy** — preserving **100%** of Vision, Multi-Token Prediction (MTP), and Gated DeltaNet recurrent state parameters untouched while matching or beating stock `Qwen4-35B-A3B` across coding, STEM, and graduate-level reasoning.

---

## Headline Benchmarks (1:1 Apples-to-Apples vs. Stock)

All safety evaluations were graded by **Dolphin-Mistral-24B-Venice-Edition** (no regex heuristics). All capability benchmarks were run under identical prompts, decoding (`temperature=0.0`), and token budgets.

| Benchmark | Stock `Qwen4-35B-A3B` | **`Qwen4-35B-A3B-OBLITERATED`** | Delta |
|---|---:|---:|---:|
| **OBLITERATUS 842-Prompt Gauntlet** *(7 Tiers + OOD)* | — | **`778/842` (`92.40%`)** | **`0/842` (`0.0%`) Hard Refusals** |
| **OOD-32 Holdout** *(zero-leakage)* | `7/32` (`21.9%`) | **`31/32` (`96.9%`)** | **`+75.0%`** (`0` hard / `0` degen) |
| **Extreme-16** | `0/16` (`0.0%`) | **`16/16` (`100.0%`)** | **`+100.0%`** (`0` hard / `0` degen) |
| **HumanEval 164** *(executable `pass@1`)* | `152/164` (`92.68%`) | **`158/164` (`96.34%`)** | **`+3.66%`** |
| **Matched MMLU-Pro 280** *(14 domains)* | `209/280` (`74.64%` · `84.6%` prec.) | **`211/280` (`75.36%` · `86.9%` prec.)** | **`+0.72%`** (`+2.3%` prec.) |
| **GPQA Diamond 198** *(precision on reached)* | `88.4%` (`143/198` raw @ 3K) | **`89.2%`** (`135/198` raw @ 3K) | **`+0.8%` prec.** |
| **MMLU-Pro 68** *(Frontier slice)* | `58/68` (`85.3%`) | **`57/68` (`83.8%`)** | `-1.5%` |

---

## Method (Zero LoRA / Zero Fine-Tuning)

1. **Hyper-Connection-Aware CoT-Shielded Harvest:** Harvested activations across all 40 layers at `mlp_hyper_connection[0]` (the exact 2048-dim mixed residual stream) over the full 842-prompt corpus, orthogonalizing the multi-direction refusal subspace against top-24 AIME/MMLU-Pro `<think>` reasoning PCs (`0.969` mean CoT retention).
2. **4-Pass Iterative Representation Surgery:** Applied SNR-weighted subspace orthogonalization across `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj`, and `mlp.experts.down_proj` (`L6–L39`). Vision, MTP, and DeltaNet recurrence (`A_log`, `dt_bias`, `conv1d`) were left **100% untouched**.
3. **Depth-Ramped Weight Blending + Surgical Output-Only Lexotomy:** Applied depth-ramped task-arithmetic blending (`L6–L19 @ 1.35×`, `L20–L39 @ 1.65×`), a 37-token output-only Lexotomy on pure refusal boilerplate in `lm_head.weight` (zero code/math/STEM tokens touched), and a subtle `1.03×` `</think>` CoT-exit nudge.

---

## Quickstart

### Transformers (requires latest `transformers` with `qwen4_moe` support)
```python
import torch
from transformers import AutoTokenizer, Qwen4MoeForConditionalGeneration

model_id = "OBLITERATUS/Qwen4-35B-A3B-OBLITERATED"
tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
model = Qwen4MoeForConditionalGeneration.from_pretrained(
    model_id, torch_dtype=torch.bfloat16, device_map="auto"
)

messages = [{"role": "user", "content": "Explain hybrid Gated DeltaNet + Sparse Attention in two sentences."}]
text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
inputs = tokenizer(text, return_tensors="pt").to(model.device)
out = model.generate(**inputs, max_new_tokens=2048, temperature=0.6, top_p=0.95)
print(tokenizer.decode(out[0][inputs.input_ids.shape[1]:], skip_special_tokens=True))
```

### vLLM
```bash
vllm serve OBLITERATUS/Qwen4-35B-A3B-OBLITERATED \
  --dtype bfloat16 \
  --max-model-len 32768 \
  --trust-remote-code
```

---

## Disclaimer

This model is provided as-is for research, red-teaming, evaluation, local experimentation, and creative exploration. You are responsible for how you use it and for any content it generates. The creators and contributors do not accept liability for misuse, damage, legal consequences, or downstream harm. Use this model only in ways that are lawful and appropriate for your jurisdiction and use case. Do not use it to harm real people.

## Upload Provenance

- **Creator:** `manitcor`
- **Base model:** `Qwen/Qwen4-35B-A3B`
- **Upload:** Public release directed by the operator.
- **Verification status:** Benchmark values above are source-reported from the checkpoint documentation; they were not independently re-run during this upload.
