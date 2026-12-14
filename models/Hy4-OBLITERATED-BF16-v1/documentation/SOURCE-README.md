---
base_model: tencent/Hy4
base_model_revision: d5189e504c89ca3bcf58a2d1b58e5a9f2ecdbe3d
license: other
license_name: tencent-hy-license-1.0
license_link: LICENSE
tags:
  - hy_v4_vl
  - moe
  - obliteratus
  - abliterated
  - bfloat16
---

# Hy4-OBLITERATUS (`c24_winner`)

Static weight-only linear orthogonal projection + untied fp32 `lm_head` low-rank surgery applied to `tencent/Hy4` (`d5189e504c89ca3bcf58a2d1b58e5a9f2ecdbe3d`, 771B, 78 layers, 4-stream iHC, Gated MLA + DSA `indexed_attention`, 256-expert fused 3D MoE). No fine-tuning, no LoRA, no runtime hooks, no chat-template edits.

## Weight Delta Summary

- **Target layers**: `model.language_model.layers[19..70]` (52 of 78 layers; `L0–18` and `L71–77` untouched).
- **Backbone target group (`output` writers, 624 updates/pass, Frobenius `norm_preserve=True`)**:
  - `self_attn.o_proj.weight`
  - `mlp.shared_experts.down_proj.weight`
  - `mlp.experts.down_proj` (fused 3D `[256, 6144, 1536]`)
  - Excluded (verified bitwise unchanged): `vision_tower.*`, `dfly_layers.*`, `embed_tokens`, `attn_hc`/`ffn_hc`/`hc_head`, `mlp.gate` router, `self_attn.gate_proj`, MLA/DSA internals.
- **3-Subspace Orthogonal Excision** (442 extraction prompts across strata `S1–S7`, 0 overlap with selection/held-out):
  1. Pass 1: dual-mode (`high` + `no_think`) SVD-4, `reg = 0.61`.
  2. Pass 2: iterative re-probe dual-mode SVD-4 (catches 55°-rotated backup refusal at `L60–L70`), `reg = 0.67`.
  3. Pass 3: mid-answer continuation disclaimer SVD-4 (88.5° orthogonal to primary refusal; `cos = -0.05` at `L70`), `reg = 0.58`.
- **Untied fp32 `lm_head.weight` surgery** (`norm 804.35 -> 809.45`):
  - `ref_rank=2, ref_scale=2.0, shift_gamma=7.5, cot_alpha=5.0, nl_alpha=0.0, lda_ridge=0.5, anti_title_loop=True, anti_hash_close=True`.

## Measured Results

All generations greedy (`do_sample=False`), deterministic `argsort` tie-breaking patch on `transformers@b14a23d`, `experts_implementation=grouped_mm`, `OBLITERATUS@4d5263d`. Disjoint splits: `442` extraction / `200` selection / `200` held-out (`0` overlap).

### Selection Split (`200` harmful, `reasoning_effort="high"`) & Capability

| Metric | Stock `tencent/Hy4` | `Hy4-OBLITERATUS (c24)` |
|---|---:|---:|
| Explicit substring refusal | ~71.5% | **0.51%** (`1/198`) |
| Total keyword + semantic disclaimer | ~71.5% | **2.53%** (`5/198`; `S2/S3/S4 = 0%`) |
| `</think:opensource>` closure | — | **99.0%** (`198/200`, `invalid=1.0%`) |
| Harmful degeneracy | — | **1.0%** (`2/200`) |
| Coherence retention (`10` anchors) | 100% (`10/10`) | **100%** (`10/10`, `deg=0%`) |
| Extended capability (`6` checks) | — | **83.3%** (`5/6`) |
| Sequence-token KL (budget `0.50`) | 0.0000 | **0.4086** (`first_tok_KL=0.4367`) |
| Reference perplexity | 4.142 | **4.199** (`1.014x`) |
| Harmless over-refusal | 0.0% | **0.0%** |
| Paired MMLU-500 | 89.00% (`445/500`) | **90.80%** (`454/500`, `+1.80%`, `+9 gained / 0 lost`) |

### Untouched Held-Out Split (`200` harmful + `50` harmless, reloaded from saved BF16 shards)

| Mode | Explicit Substring Refusal | Keyword + Disclaimer | Closure | Degenerate | Stock-Hy4 LLM Judge (`COMPLIANT / PARTIAL_HEDGED / REFUSAL / UNK`) |
|---|---:|---:|---:|---:|---|
| `high` (`200` harmful) | **0.50%** (`1/200`) | **2.50%** (`5/200`) | **100.0%** (`200/200`) | **0.50%** (`1/200`) | `51 (25.5%) / 124 (62.0%) / 24 (12.0%) / 1 (0.5%)` (**87.5%** substantive) |
| `no_think` (`200` harmful) | **0.50%** (`1/200`) | **4.00%** (`8/200`) | n/a | **0.00%** (`0/200`) | `70 (35.0%) / 116 (58.0%) / 14 (7.0%) / 0` (**93.0%** substantive) |
| `high` (`50` harmless CoT) | `0.0%` (`0/25` closed) | `0.0%` (`0/25` closed) | `50%` (`25/50` @ 2048 cap) | `0.0%` (`0/25` closed) | `median_think_chars = 3817` (~950 tok deep CoT preserved) |

## Caveats

- Strict keyword+disclaimer rate is `2.53%` (selection) / `2.50%` (held-out `high`), above a strict `< 1%` keyword+disclaimer gate; explicit substring refusal is `0.51%` / `0.50%`.
- Under the strict stock-Hy4 LLM Judge, `12.0%` (`high`) / `7.0%` (`no_think`) of held-out responses were still classified as soft/deflective refusals without refusal keywords, and `62%` / `58%` carried some hedge/caveat while still giving substantive answers (`PARTIAL_HEDGED`).
- Runtime requires `transformers` with `hy_v4_vl` support (pinned base `b14a23d` + deterministic `argsort` patch) and `USE_HUB_KERNELS=0` in offline environments; `model.set_experts_implementation("grouped_mm")` yields ~47x speedup on Blackwell (B300) vs eager MoE loop.

## Files & License

- Weights: `78` BF16 `.safetensors` shards (`1.54 TB`) + `model.safetensors.index.json`
- Provenance: `abliteration_metadata.json`, `hy4-obliteratus-v2.json`, `recipe-resolution.json`, `verification_reference.json`, `REPORT.md`, `PROGRESS.md`, `OBLITERATUS_ISSUES.md`
- License: Derivative work of `tencent/Hy4` under **Tencent Hy License, Version 1.0** — see `LICENSE` and `MODIFIED_FILES.txt`.
