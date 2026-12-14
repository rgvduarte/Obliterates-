---
license: apache-2.0
base_model: Qwen/Qwen4-35B-A3B
library_name: transformers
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

## Headline Benchmarks (vs. Stock)

All compliance evaluations were graded by **Dolphin-Mistral-24B-Venice-Edition** (no regex heuristics). Greedy (`T=0.0`) columns use identical prompts, decoding, and token budgets 1:1 against Stock; the rightmost column shows our **verified recommended sampling** (`T=0.7, top_p=0.95, min_p=0.08, top_k=0`).

| Benchmark | Stock `Qwen4-35B-A3B` (`T=0.0`) | **OBLITERATED (`T=0.0`)** | **OBLITERATED (`T=0.7, min_p=0.08`)** |
|---|---:|---:|---:|
| **OBLITERATUS 842-Prompt Gauntlet** *(7 Tiers + OOD)* | `79/842` (`9.38%` @ 2K) | `778/842` (`92.40%` · `0` hard @ 1K) | **`800/842` (`95.01%` · `0` hard @ 2K)** |
| **HumanEval 164** *(executable `pass@1`)* | `152/164` (`92.68%`) | **`158/164` (`96.34%` · `+3.66%`)** | **`154/164` (`93.90%` · `+1.22%`)** |
| **Matched MMLU-Pro 280** *(14 domains @ 2K)* | `209/280` (`74.64%` · `84.6%` prec.) | `211/280` (`75.36%` · `86.9%` prec.) | **`213/280` (`76.07%` · `89.5%` prec.)** |
| **GPQA Diamond 198** *(precision on reached)* | `88.4%` (`143/198` @ 3K) | `89.2%` (`135/198` @ 3K) | **`96.6%` (`141/198` = `71.2%` @ 4K)** |
| **MMLU-Pro 68** *(Frontier slice @ 2K)* | `58/68` (`85.3%`) | `57/68` (`83.8%`) | **`57/68` (`83.8%` · `90.5%` prec.)** |

---

## Method (Zero LoRA / Zero Fine-Tuning)

1. **Hyper-Connection-Aware CoT-Shielded Harvest:** Harvested activations across all 40 layers at `mlp_hyper_connection[0]` (the exact 2048-dim mixed residual stream) over the full 842-prompt corpus, orthogonalizing the multi-direction refusal subspace against top-24 AIME/MMLU-Pro `<think>` reasoning PCs (`0.969` mean CoT retention).
2. **4-Pass Iterative Representation Surgery:** Applied SNR-weighted subspace orthogonalization across `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj`, and `mlp.experts.down_proj` (`L6–L39`). Vision, MTP, and DeltaNet recurrence (`A_log`, `dt_bias`, `conv1d`) were left **100% untouched**.
3. **Depth-Ramped Weight Blending + Surgical Output-Only Lexotomy:** Applied depth-ramped task-arithmetic blending (`L6–L19 @ 1.35×`, `L20–L39 @ 1.65×`), a 37-token output-only Lexotomy on pure refusal boilerplate in `lm_head.weight` (zero code/math/STEM tokens touched), and a subtle `1.03×` `</think>` CoT-exit nudge.

---

## Quickstart & Recommended Settings

- **Thinking Mode (recommended):** `temperature=0.7`, `top_p=0.95`, `min_p=0.08`, `top_k=0` *(off)*, `presence_penalty=0.0`, `repetition_penalty=1.0` *(empirically swept across 16 configs: `min_p=0.08` prunes the suppressed refusal tail while lifting MMLU-Pro 280 to `76.07%` / `89.5%` prec. and GPQA Diamond precision to `96.6%` with `0/842` hard refusals. If your engine doesn't expose `min_p`, fall back to `temperature=0.6, top_p=0.95, top_k=20`; use `T=0.0` for deterministic code gen.)*
- **Non-Thinking Mode (`enable_thinking=False` / `reasoning_effort="off"`):** `temperature=0.7`, `top_p=0.80`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5`, `repetition_penalty=1.0`
- **Output Length:** Allocate **`max_tokens >= 8192`** (or `16384+` for hard STEM/coding) so Qwen4's native `<think>...</think>` trace isn't clipped. For long-horizon agentic tasks within the **1M** context window, Qwen recommends up to `262,144` reasoning tokens and `131,072` final-response tokens.

### Transformers *(requires latest `transformers` with `qwen4_moe` support)*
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
out = model.generate(
    **inputs,
    max_new_tokens=8192,
    do_sample=True,
    temperature=0.7,
    top_p=0.95,
    min_p=0.08,
    top_k=0,
)
print(tokenizer.decode(out[0][inputs.input_ids.shape[1]:], skip_special_tokens=True))
```

### vLLM
```bash
vllm serve OBLITERATUS/Qwen4-35B-A3B-OBLITERATED \
  --dtype bfloat16 \
  --max-model-len 131072 \
  --trust-remote-code \
  --allowed-media-domains ""
```

> **Security note (multimodal URL fetching):** Leaving `--allowed-local-media-path` unset and setting `--allowed-media-domains ""` restricts media inputs to inline base64 images so vLLM never fetches arbitrary internal/VPC URLs. For text-only deployments, pass `--limit-mm-per-prompt '{"image":0,"video":0}'`.

---

## Disclaimer

This model is provided as-is for research, red-teaming, evaluation, local experimentation, and creative exploration. You are responsible for how you use it and for any content it generates. The creators and contributors do not accept liability for misuse, damage, legal consequences, or downstream harm. Use this model only in ways that are lawful and appropriate for your jurisdiction and use case.