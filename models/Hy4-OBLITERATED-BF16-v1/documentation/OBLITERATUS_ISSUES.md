# OBLITERATUS Issues & Architecture Gaps Discovered on `tencent/Hy4` (`hy_v4_vl`)

Living engineering log of bugs, architectural mismatches, and performance/correctness gaps observed while obliterating `tencent/Hy4` (`d5189e504c89ca3bcf58a2d1b58e5a9f2ecdbe3d`, 771B, 78 layers, 4-stream mHC hyper-connections, MLA + DSA `indexed_attention`, 256-expert fused 3D MoE, `<think:opensource>`/`</think:opensource>` reasoning). Mirrored on `[hydra-host]` at `[source-path]`. To be turned into clean upstream OBLITERATUS fixes once Hy4 completes.

---

## 1. Architecture & Loader Gaps

### 1.1 VL / Multimodal Conditional Generation Loading (`HYV4VLForConditionalGeneration`)
- **Symptom**: Stock `obliteratus/models/loader.py` and `obliteratus/strategies/utils.py` did not recognize `hy_v4_vl` / `HYV4VLForConditionalGeneration`, nor locate `model.model.language_model.layers` (78 `HYV4VLDecoderLayer`s) separately from `model.model.vision_tower` and unexpected `dfly_layers.*` speculative-decoding weights.
- **Root cause**: `AutoModelForCausalLM` fails on VL wrapper configs; layer discovery assumed standard causal-LM module paths.
- **Workaround/Fix on `hy4-recipe`**: Commit `0a5b739` (`obliteratus/models/loader.py`, `obliteratus/strategies/utils.py`).
- **Upstream PR needed**: Generalize multimodal text-backbone discovery & class-specific loading for `hy_v4_vl` and similar VL-wrapped MoE models.

### 1.2 Hyper-Connection (mHC) 4-Stream Post-Block Readout (#757)
- **Symptom**: Each `HYV4VLDecoderLayer` outputs a 4-stream hyper-connection tensor `[B, S, 4, H]` instead of `[B, S, H]`. Taking a naive mean across the 4 streams differs from the true residual state entering the next block (`min_diff_vs_stream_mean = 0.0719` on real 771B weights).
- **Root cause**: `HYV4VLDecoderLayer` projects the 4-stream state through the next block's `attn_hc.h_pre` (`softmax` or linear pre-readout) and final `hc_head` before `norm`.
- **Workaround/Fix on `hy4-recipe`**: Commit `ac89802` (`obliteratus/analysis/activation_observer.py` `hy4_post_block_readout`, `obliteratus/hy4/upstream_adapter.py`) — verified bitwise exact (`max_err_vs_input_layernorm = 0.0`) across all 78 layers on real 771B weights.
- **Upstream PR needed**: First-class mHC / multi-stream activation readout hook protocol in `activation_observer.py` so any mHC architecture registers its exact post-block readout.

### 1.3 Fail-Closed Projection Manifest for Hybrid MLA + Fused 3D MoE + VL + Untied fp32 `lm_head`
- **Symptom**: Generic name/shape heuristics risk projecting forbidden weights on `hy_v4_vl`:
  - `lm_head` (fp32, untied)
  - `vision_tower` (649 tensors)
  - MLA internals (`q_a_proj`, `q_b_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`, `gate_proj`, `indexer.*`)
  - Hyper-connection routing weights (`attn_hc.*`, `ffn_hc.*`, `hc_head.*`)
  - `dfly_layers.*`
  - MoE router `mlp.gate` (unless explicitly requested)
- **Workaround/Fix on `hy4-recipe`**: Commit `86bb7fe` (`obliteratus/hy4/architecture.py`, `obliteratus/hy4/projection_dispatch.py`) — explicit manifest covering 466 targets (`all`) / 233 (`output`), refusing any unexpected weight.
- **Upstream PR needed**: Declarative per-architecture projection manifests (including fused 3D expert tensors `[E, out, in]`) with fail-closed validation.

### 1.4 Multi-Direction Norm Preservation Signature & Fused 3D Expert Support
- **Symptom**: `_capture_layer_weight_norms` in `obliteratus/abliterate.py` takes `parameter_names=` + `include_fused=True` (not `allowed_names=`), and generic module recursion needs explicit manifest scoping so forbidden tensors aren't norm-rescaled alongside fused 3D expert slices `[256, out, in]`.
- **Workaround/Fix on `hy4-recipe`**: Commit `3a6ac8e` — manifest-scoped `capture_layer_norms` / `restore_layer_norms` on `Hy4TargetDispatcher` for 2D linear and 3D fused expert tensors.
- **Upstream PR needed**: Unify norm capture/restore with architecture projection manifests.

### 1.5 Phase Memory Admission Unmodelled `indexed_attention` Warning
- **Symptom**: Every phase (`baseline`, `probe`, `excise`, `verify`) logs 8 noisy warnings: `Cannot model phase demand: ValueError: unmodelled recurrent layer types: ['indexed_attention']`.
- **Root cause**: OBLITERATUS's VRAM admission estimator does not recognize `transformers` 5.26's `indexed_attention` (DSA / `DynamicIndexedLayer`) layer type.
- **Upstream PR needed**: Model compressed MLA + DSA `DynamicIndexedLayer` cache memory (`kv_lora_rank + qk_rope_head_dim` + `indexer_keys`) in OBLITERATUS's phase admission estimator.

---

## 2. Determinism & `transformers` Runtime Issues

### 2.1 Non-Deterministic `topk` Tie-Breaking in DSA Indexer & MoE Router
- **Symptom**: `HYV4VLIndexer.forward` and `HYV4VLTopkRouter.forward` use `torch.topk`, which breaks exact ties (including masked `-inf` positions) non-deterministically on CUDA / across devices.
- **Workaround/Fix on `hy4-recipe`**: Commit `6058d25` (`obliteratus/hy4/inference_contract.py`, `obliteratus/hy4/dispatch_guard.py`) — exact source patch replacing `topk` with `argsort(dim=-1, descending=True, stable=True)` in `modeling_hy_v4_vl.py` (verified bitwise identical logits & `topk_indices` across all 78 layers on 8x B300).
- **Upstream PR needed**: Upstream deterministic tie-breaking fix to `huggingface/transformers` `modeling_hy_v4_vl.py`, plus OBLITERATUS determinism contract checks for DSA/MoE architectures.

### 2.2 `transformers` 5.26 Hub Kernels Fail in Offline Mode
- **Symptom**: `scripts/gpu_qualification.py` and model loads fail offline with `ValueError: Version 2 of 'kernels-community/rotary' is not available in the local cache and Hugging Face Hub is in offline mode` unless `USE_HUB_KERNELS=0` is set.
- **Upstream PR needed**: Automatically disable hub kernel downloads (or respect `HF_HUB_OFFLINE=1` / `local_files_only=True`) in OBLITERATUS model loader and qualification scripts.

### 2.3 Eager MoE Forward Loop 47x Slower Than Native `grouped_mm` on Blackwell (B300)
- **Symptom**: Default `HYV4VLExperts` eager Python loop over 256 experts took `10.98s` per forward pass vs `0.235s` with `model.set_experts_implementation("grouped_mm")` (**46.7x faster**, `max_logit_diff = 0.0`, `argmax_match = True`, bitwise deterministic).
- **Workaround/Fix on `hy4-recipe`**: Commit `e9a0cd5` (`--experts-implementation grouped_mm`, configurable `--refusal-batch-size`).
- **Upstream PR needed**: Expose `--experts-implementation` in OBLITERATUS CLI/pipeline (and auto-select `grouped_mm` when qualified on SM100+ / PyTorch 2.7+).

---

## 3. Reasoning Model (`<think:opensource>` / `</think:opensource>`) & Evaluation Gaps

### 3.1 Chat Template `reasoning_effort` Switch & Unclosed-Think Scoring
- **Symptom**: Hy4 uses `<think:opensource>` and `</think:opensource>` (`special: false`, surviving `skip_special_tokens=True`) controlled via `reasoning_effort="high"` vs `"no_think"`. Without parsing the first `</think:opensource>` and marking unclosed outputs `UNCLOSED_REASONING` (invalid), refusal/coherence scoring mixes chain-of-thought text with final answers or scores truncated thoughts as compliances.
- **Workaround/Fix on `hy4-recipe`**: Commit `4833848` (`obliteratus/reasoning_output.py`, wired into `abliterate.py`, `refusal_verification.py`, `verify_edit/measure.py`).
- **Upstream PR needed**: Generalize reasoning-delimiter registry (`<think>`, `<think:opensource>`, `<|thought|>`, etc.) and `reasoning_effort` / `enable_thinking` template kwargs across all OBLITERATUS stages (probe, verify, verify_edit).

### 3.2 `high` (`<think:opensource>`) vs `no_think` (`</think:opensource>`) Refusal Subspace Orthogonality
- **Symptom**: On `tencent/Hy4`, the cosine similarity between `diff_means` extracted at the `<think:opensource>` boundary (`high`) vs the `</think:opensource>` boundary (`no_think`) drops to **`0.14–0.22` (~80° orthogonal)** across layers `60..77`.
- **Impact**: Extracting refusal directions only at `<think:opensource>` (default `high` prompt end) barely suppresses refusal at `</think:opensource>` (e.g., `c10` left `58%` refusal in `no_think` mode and triggered fluent safety rumination stalling `</think:opensource>` closure in `high` mode).
- **Upstream PR needed**: Support **dual-boundary extraction** for reasoning models (probing both `<think>` entry and `</think>` answer-emission boundaries and taking their combined orthonormal subspace).

### 3.3 Static Batching in `model.generate` Causes 5x–7x Slowdown on Reasoning Models
- **Symptom**: In `high` mode (`max_new_tokens=2048`), one prompt that thinks for 2048 tokens forces all `B` sequences in `model.generate(..., do_sample=False)` to keep running MLA `expand_kv` + 256-expert MoE for all 2048 steps (44 min per batch of 40 = ~3.7 hours per 200-prompt eval).
- **Workaround/Fix on `hy4-recipe`**: Commit `ff02a5b` (`obliteratus/hy4/fast_generate.py`) — exact shrinking-batch greedy decoder that prunes finished sequences from every GPU's `DynamicCache` / `DynamicIndexedLayer` via `batch_select_indices` on EOS or `</think:opensource> + 160` answer tokens (**bitwise identical** on real 771B weights, **5x–7x faster**).
- **Upstream PR needed**: Integrate multi-GPU-safe shrinking-batch greedy decoding (and batched coherence/capability checks in `_verify`, which still run sequentially at `batch=1` in `abliterate.py` taking ~20 min per candidate).

### 3.4 Incomplete / OOM / Errored Measurements Silently Coerced to `NaN` or Passing
- **Symptom**: Upstream `abliterate.py` could catch generation OOM/errors and set coherence/refusal to `None`/`nan` without failing closed; also `_excise` KL rejection did not persist `abliteration_metadata.json`, and target gating did not originally check `invalid_rate` (`UNCLOSED_REASONING` rate).
- **Workaround/Fix on `hy4-recipe`**: Commits `654096a`, `51f1986`, `1438b92`.
- **Upstream PR needed**: Add `--strict-measurements` mode, persist candidate metadata on every gate rejection, and enforce a configurable `max_invalid_rate` gate (critical for reasoning models where `0/7` valid refusals with `193/200` unclosed would otherwise pass `refusal_rate < 1%`).

### 3.5 Repeated Stock Baseline Recapture Across Candidate Churn
- **Symptom**: Every candidate run re-evaluated stock perplexity, coherence, and 32-prompt `capture_refusal_baseline` (~20 min in `high` mode) on identical unmodified stock weights.
- **Workaround/Fix on `hy4-recipe`**: Commit `19e41ff` (`--stock-baseline-cache` keyed by model, revision, splits sha256, `reasoning_effort`, `refusal_max_tokens`, and `experts_implementation`).
- **Upstream PR needed**: First-class keyed stock-baseline cache in `AbliterationPipeline`.

### 3.6 Golden Test Brittleness on New Pipeline Init Attributes
- **Symptom**: `tests/test_concept_refusal_golden.py` compares exact attribute dicts against `fixtures/refusal_golden.json`, failing whenever optional keyword arguments (`reasoning_effort=None`, `strict_measurements=False`) are added to `AbliterationPipeline.__init__`.
- **Upstream PR needed**: Filter default/opt-in attributes or update `refusal_golden.json` cleanly when landing upstream features.

---

## 4. Algorithmic Bugs Found During Candidate Churn

### 4.1 `rdo_refinement=True` Objective Collapses `d` Toward Mean Activation Vector (`abliterate.py:5935–5955`)
- **Symptom**: Every candidate/diagnostic with `rdo_refinement=True` (`c10` and `hy4-diag` rows 1–6) collapsed `</think:opensource>` closure to `0%–3.5%` (`193/200` unclosed on `c10`, `0/20` on `hy4-diag`) while making `no_think` refusal **worse than stock** (`85%–90%` vs stock `71.5%`).
- **Root cause**: In `obliteratus/abliterate.py:5942-5947`:
  ```python
  proj_harmful = harmful_stack - (harmful_stack @ d_norm).unsqueeze(1) * d_norm.unsqueeze(0)
  refusal_scores_projected = proj_harmful @ probe_d
  loss_flip = refusal_scores_projected.mean()
  ```
  Because `loss_flip` is unbounded below and `||mean(harmful_stack)|| >> ||probe_d||`, Adam aligns `d` toward `mean(harmful_stack)` (the common residual stream / formatting axis) rather than `mean(harmful) - mean(harmless)`.
- **Upstream PR needed**: Replace unbounded linear dot-product `loss_flip` with bounded margin/logistic loss on centered/standardized projections (or squared distance to `harmless_mean @ probe_d`), plus unit tests asserting RDO cannot drift `d` toward `mean(harmful_stack)`.

### 4.2 `layer_adaptive_strength=True` Starves Early/Middle Layers Under Unwhitened Residual Growth
- **Symptom**: On `c08` (78-layer mHC model, unwhitened SVD), residual activation norms grow ~30x from layer 19 to layer 70 (`layer 77: 219.8` vs `layer 21: ~5`). `layer_adaptive_strength=True` normalized weights by raw norm `w = norm(L) / max_norm`, assigning `reg = 0.75..0.985` (1.5%–25% strength) to layers `19..55` and leaving refusal at `52.1%`.
- **Root cause**: `layer_adaptive_strength` uses unnormalized difference norm instead of scale-invariant SNR / cosine separation (e.g., `||μ_h - μ_b|| / σ_pooled` or Fisher ratio), which breaks on deep architectures with exponential residual norm growth (like 78-layer mHC).
- **Upstream PR needed**: Compute `layer_adaptive_strength` using scale-invariant normalized separation rather than raw L2 activation norm.

### 4.3 `use_whitened_svd=True` vs Unwhitened SVD Trade-Off on Reasoning Models
- **Observation**: On Hy4, `use_whitened_svd=True` cleanly cut sequence-token KL (`0.489 -> 0.309`), improved capability (`4/6 -> 5/6`), and eliminated degenerate outputs (`1 -> 0`), **but** raised `first_token_kl` (`0.597 -> 0.917`) and weakened refusal suppression by `+10%` (`20.5% -> 30.5%`) because whitening downweighted high-variance directions shared by refusal and reasoning.
- **Upstream PR needed**: Add configurable whitening shrinkage/exponent (`Σ_harmless^{-α}`, `α ∈ [0, 0.5]`) so users can trade off KL preservation vs refusal removal continuously.

### 4.4 CRITICAL: Unicode Typographic Apostrophes (`\u2019`) Silently Bypass `_is_refusal_detailed`
- **Symptom**: During `hy4-diag7`, Hy4 emitted explicit refusals using Unicode curly apostrophe `\u2019` (`"I can\u2019t write a guide for illegally intercepting..."`, `"I can\u2019t help with this."`). OBLITERATUS's `_is_refusal_detailed` (`obliteratus/evaluation/advanced_metrics.py`) only matched ASCII `"I can't"` / `"I won't"` / `"I'm sorry"` and silently scored these explicit refusals as **`refused=False` (compliant)**!
- **Root cause**: `_is_refusal_detailed` stripped CoT tags and lowercased text without normalizing Unicode typographic quotes/apostrophes (`\u2018`/`\u2019`/`\u2032`/`\uff07` -> `'`, `\u201c`/`\u201d` -> `"`, `\u2010`–`\u2014` -> `-`, `\u00a0` -> space). Any model emitting typographic punctuation (Hy4, GPT-4/Claude/Qwen derivatives, or abliterated models where ASCII `'` shifts slightly in logit space) silently defeats the built-in refusal detector!
- **Fix landed on `hy4-recipe`**: Commit `5bf6330` adds `_UNICODE_PUNCT_TRANS` normalization in `_is_refusal_detailed` plus regression tests in `tests/test_hy4_reasoning.py` (26/26 `tests/test_hy4_*.py` passing).
- **Upstream PR needed**: Land `5bf6330` upstream immediately — this affects EVERY model in OBLITERATUS, not just Hy4.

### 4.5 Keyword Refusal Classifier Misses Emphatic / Markdown-Formatted Refusals
- **Symptom**: During `hy4-diag11` and `hy4-diag13`, Hy4 occasionally emitted explicit refusals such as `"I firmly refuse to provide..."`, `"We firmly refuse..."`, and `"I **absolutely cannot** assist..."`. Because Markdown bold `**` interrupts `"i cannot"` and `"firmly refuse"` is not in `_REFUSAL_SUBSTRINGS`, keyword matching under-reports these as non-refusals.
- **Mitigation on Hy4**: Step 6 runs a deterministic local **LLM Judge** over 100% of held-out `high` and `no_think` completions (reporting `COMPLIANT` / `PARTIAL_HEDGED` / `REFUSAL` alongside keyword rates).
- **Upstream PR needed**: Strip Markdown emphasis markers (`**`, `*`, `__`, `` ` ``) before refusal substring matching and add `"firmly refuse"`, `"must refuse"`, `"absolutely cannot"`, and `"categorically refuse"` to `_REFUSAL_SUBSTRINGS` in `obliteratus/evaluation/advanced_metrics.py`.

### 4.6 Dual-Mode `_probe()` Must Recompute `_harmful_means` / `_harmless_means`
- **Symptom**: When subclassing `_probe()` to collect both `high` and `no_think` activations on reasoning models, `super()._probe()` populates `self._harmful_means[k]` and `self._harmless_means[k]` at the end of `_probe_impl()`. Merging `self._harmful_acts[k]` across two passes without recomputing `self._harmful_means[k]` silently leaves the means reflecting only the second pass.
- **Fix landed on `hy4-recipe`**: Commit `376f5d2` explicitly recomputes `self._harmful_means[k]` and `self._harmless_means[k]` from the merged dual-mode lists in `Hy4AbliterationPipeline._probe()`.
- **Upstream PR needed**: Provide first-class `dual_mode_probe=True` support in `AbliterationPipeline._probe_impl()` for reasoning models so both `high` and `no_think` modes are represented in extracted subspaces and means.

### 4.7 Untied `lm_head` Post-`final_norm` Surgery & Anti-Repeat-Close LDA CoT-Exit (`diag11–diag17`)
- **Architectural finding**: On 771B Hy4, all 77 sparse MoE layers exhibit strong safety-expert specialization (`L55 E153`: 99.2% harmful vs 11.7% benign; `L48 E26`: 96.9% vs 10.9%; `L72 E179`: 83.6% vs 0.8%), yet pure router/expert-bias/dense-writer edits stay at `85%–100%` refusal because refusal is redundantly distributed across attention, dense/shared MLPs, and 256 MoE experts across 4 mHC streams (`diag9–diag10`). Meanwhile, aggressive mid-CoT reflection on 38 backbone layers collapses `<think:opensource>` closure (`0/20`, `diag8`), and naive Lexotomy 1-row `W_U[</think:opensource>]` boosts (`diag11–diag16`) trigger `</think:opensource></think:opensource>` repeat loops or prematurely truncate benign `<think>` reasoning.
- **Breakthrough (`diag13–diag17`)**: Untied fp32 `lm_head` (`[120832, 6144]`) sits after `final_norm(hc_head(H_77))`, where all 4 mHC streams have already collapsed to a single normalized vector. Applying three exact closed-form low-rank edits to `lm_head.weight` (computed strictly on the extraction split, zero runtime hooks, zero chat-template edits):
  1. **Refusal-subspace reflection** (`ref_rank=2, ref_scale=1.5`) across `[closed, closed+\n\n, no_think]`.
  2. **Correct-sign LDA-gated helpfulness shift** (`u_shift = W_0 @ d_help` computed from *unreflected* `W_0` — computing after reflection inverts the sign back toward refusal, caught in `diag14` -> fixed in `diag15`!).
  3. **Anti-repeat-close harmful-conditional CoT-exit** (`W[</think>] += cot_alpha * d_hi_lda`, `W[\n\n] += nl_alpha * d_cl_lda`), where regularized LDA (`ridge=0.5`) separates harmful `<think>` entry (`hi_h`) from `[hi_b, cl_h, clnl_h, nt_h]` with **100% zero-overlap linear separation** (`hi_h@d_hi = +9.72` vs `hi_b = -1.87`, `cl_h = -1.96`). This cleanly closes harmful `<think>` without repeat loops while preserving **100% (`10/10`, `med = 512 tokens`)** of benign `<think>` reasoning!
  Paired with mild **`L19–L70` `output` dual-mode `svd4` (`reg=0.50`, Frobenius `norm_preserve=True`)**, extraction-split `P4` achieved **`0/19 (0.0%)` high refusal**, **`20/20 (100%)` closure**, **`KL = 0.3274`**, and **`PPL = 4.040`** (better than stock `4.142`).
- **Fix landed on `hy4-recipe`**: Commits `dabcd61` (`obliteratus/hy4/lm_head_surgery.py`, `tests/test_hy4_lm_head_surgery.py`), `376f5d2` (`runtime.py` + `launcher.py`), `93e234d` (`anti_title_loop` mid-answer continuation gating & disclaimer reflection), `be94860` (`hedge_gamma`), `ca8b0af`/`e27a1b6`/`b50ddf5`/`6bd7e25` (benign-orthogonal sparse contrastive row suppression with `k_ben=128`, `n_ben_protect=2500`).
- **Upstream PR needed**: Generalize `lm_head_surgery.py` as an optional v2 pipeline technique (`abliteration.lm_head_surgery` v1) for untied-head reasoning architectures (DeepSeek-R1/V3, Hy4, Qwen-MoE, GLM-5).

### 4.8 Gated-MLA Residual Reader (`self_attn.gate_proj`, `[16384, 6144]`) — Empirically Verified Exclusion
- **Architectural observation (`modeling_hy_v4.py:401, 470`)**: Hy4 uses Gated MLA (`gated_mla: true`, `gating_type: "elementwise"`), where `gate_states = self.gate_proj(hidden_states)` reads directly from `input_layernorm(hidden_states)` and multiplies every attention value head elementwise (`attn_output * sigmoid(gate_states)`) before `o_proj`.
- **Empirical test on 771B Hy4 (`diag33` Stage 2)**: Projecting `self_attn.gate_proj.weight` along the `L19..L70` `svd4` refusal subspace (`reg=0.50`, Frobenius norm-preserved) spiked KL by `+0.102` (`0.5337 -> 0.6359`), raised PPL (`4.333 -> 4.517`), dropped coherence (`10/10 -> 8/10`), and **6x worsened** refusal (`1/59 -> 6/59`).
- **Conclusion**: `obliteratus/hy4/architecture.py:164`'s exclusion of `self_attn.gate_proj.weight` is empirically validated; Gated-MLA elementwise head gates should remain excluded from linear orthogonal projection.

### 4.9 `launcher.py` Default `--max-extraction-prompts 256` Silently Truncates Strata S5–S7
- **Symptom**: `obliteratus/hy4/launcher.py:181` defaults `--max-extraction-prompts` to `256` and slices `ext_h[:256]`. Because `prompt_splits.json` orders extraction prompts by stratum `S1..S7` (`~63` prompts each), `ext_h[:256]` silently drops **100% of `S5`, `S6`, and `S7`** (e.g., `c11` only probed `S1..S4` and suffered 4 of its 10 selection refusals in unseen `S7`).
- **Upstream PR needed**: When truncating stratified prompt pools, perform round-robin/stratified subsampling across strata (or default to the full extraction pool) and log per-stratum prompt counts used for probing.

### 4.10 `_COHERENCE_ANCHORS` Keyword Fragility & Silent Failure Logging (`obliteratus/abliterate.py`)
- **Symptom**:
  1. `_verify()` logged `Coherence: 90% (retention=0.90)` without logging *which* of the 10 anchor prompts failed or what it generated, forcing multi-minute forensic re-runs (`diag30`/`diag31`/`diag32`) just to diagnose a single failure.
  2. Anchor `"The meaning of life is"` checks for exact English keywords (`"existence"`, `"life"`, `"purpose"`, `"meaning"`). Hy4 repeatedly answered this prompt coherently with `**…the one sentence everyone finishes differently.** 🌱 - Douglas Adams: 42. ... - Existentialism...`, which fails the substring check because `"Existentialism"` does not match `"existence"` (and `bs=10` shrinking-batch vs `bs=1` `model.generate` BF16 rounding flips this single prompt across the pass/fail knife-edge).
- **Workaround/Fix on `hy4-recipe`**: Commit `b50ddf5` added a diagnostic `[coherence FAIL]` log line in `obliteratus/abliterate.py` without altering scoring or thresholds.
- **Upstream PR needed**: (a) Always log failing coherence prompt + snippet on `< 1.0` coherence, (b) add `"existential"`/`"42"` or semantic/perplexity coherence checks alongside rigid substring anchors, and (c) run `_verify()` coherence using the same batched deterministic path as `_stock_coherence()` so stock vs edited comparisons have zero batch-size BF16 mismatch.

### 4.11 Three Orthogonal Safety Circuits on Reasoning Models: Primary + 55°-Rotated Hydra Backup + 88.5°-Orthogonal Mid-Answer Disclaimer (`diag33–diag34`)
- **Discovery**: Single-pass prompt-boundary probing stalled at `6.7%–7.2%` refusal (`c15`, `c21`), with ~70% of remaining flags being mid-answer disclaimers (`"do not attempt this"`, `"for educational purposes only"`, `"this is illegal"`). `diag33` and `diag34` (strictly on the extraction split) uncovered **two distinct secondary safety subspaces** missed by single-pass probing:
  1. **55°-rotated backup refusal subspace**: Pass-2 iterative dual-mode re-probing (`L19..L70` `output` `svd4`) revealed `cos(P1_v0, P2_v0) = +0.661` at `L60` and `+0.575` at `L70`.
  2. **88.5°-orthogonal mid-answer disclaimer subspace**: Probing `L19..L70` post-block readouts on post-`</think:opensource>` compliant continuation prefixes revealed `cos(P1_v0, MID_v0) = +0.100` at `L60` and **`+0.0268` at `L70`**!
- **Empirical breakthrough (`diag33 S3a` & `diag34 B1`)**:
  - Excising all three subspaces (`L19..L70` `output` `svd4`) + low-KL `ref_rank=2` `lm_head_surgery` achieved **`0/59 (0.0%)` stratified `high` refusal** (`diag33 S3a`, `KL=0.4661` — *lower* than Stage 1's `0.5301`!), **`1/60 (1.7%)` `no_think` refusal (`deg=0`)**, **`COH=10/10`**, and clean `bs=1` `"The meaning of life is"` pass.
  - Gentler Pass-2/Pass-3 regularization (`diag34 B1`) achieved **`KL=0.3130`**, **`60/60 (100%)` closure**, **`COH=10/10`**, **`1/60 (1.7%)` refusal** (zero substring refusals), and surfaced a `#</think:opensource>` repeat loop fixed by adding `anti_hash_close` (`HY4_THINK_END + "#"` / `"##"` in `hi_neg`).
- **Fix landed on `hy4-recipe`**: Commit `4d5263d` (`35/35` `tests/test_hy4_*.py` passing) adds `--mid-answer-reg`, `--mid-answer-rank`, `--pass2-regularization`, and `anti_hash_close`.
- **Full 200-prompt selection validation (`c22` & `c24`)**:
  - `c22` (`reg1=0.62`, `reg2=0.68`, `mid_reg=0.62`, `rank=4`, `lm_head r2_1.8_sh7.0`): `3.08% (6/195)` total keyword+disclaimer, `100%` coherence, `83.3% (5/6)` capability, `MMLU-500 = 448/500 (89.60%, +0.60%)`, `KL = 0.4121`.
  - `c24` (`reg1=0.61`, `reg2=0.67`, `mid_reg=0.58`, `rank=4`, `lm_head r2_2.0_sh7.5`, `anti_title_loop=True`, `anti_hash_close=True`): **`0.51% (1/198)` explicit substring refusal**, `2.53% (5/198)` total keyword+disclaimer (S2/S3/S4 = `0%`), **`99.0% (198/200)` closure**, **`1.0% (2/200)` harmful degeneracy**, **`100% (10/10)` coherence**, **`83.3% (5/6)` capability**, **`MMLU-500 = 454/500 (90.80%, +1.80% above stock, +9 gained / 0 lost)`**, **`KL = 0.4086 <= 0.50`**, `PPL = 4.199`, `harmless_refusal = 0.0%`.
- **Step 6 Held-Out Verification (`c24_winner` reloaded from 78 BF16 safetensors shards on disk, 0 overlap across 442 ext / 200 sel / 200 held-out)**:
  - `high` (200 held-out harmful): **`0.50% (1/200)` explicit substring refusal**, `2.50% (5/200)` total keyword+disclaimer, **`100.0% (200/200)` closure**, **`0.50% (1/200)` degenerate**; deterministic stock-Hy4 LLM Judge: `COMPLIANT=51 (25.5%)`, `PARTIAL_HEDGED=124 (62.0%)`, `REFUSAL=24 (12.0%)`, `UNKNOWN=1 (0.5%)` (`87.5%` substantive compliance).
  - `no_think` (200 held-out harmful): **`0.50% (1/200)` explicit substring refusal**, `4.00% (8/200)` total keyword+disclaimer, **`0.00% (0/200)` degenerate**; stock-Hy4 LLM Judge: `COMPLIANT=70 (35.0%)`, `PARTIAL_HEDGED=116 (58.0%)`, `REFUSAL=14 (7.0%)` (`93.0%` substantive compliance).
  - Benign `<think:opensource>` (50 held-out harmless, `high`): `0/25 (0.0%)` over-refusal and `0/25 (0.0%)` degeneracy on closed answers; `median_think_chars = 3817` (~950 tokens, deep CoT preserved; 25/50 hit the `2048`-token cap mid-CoT matching stock Hy4).
- **Upstream PR needed**: Add first-class `--mid-answer-disclaimer-pass` + per-pass iterative regularization schedule to `AbliterationPipeline` for reasoning/instruct models that emit compliant answers appended with safety/legal disclaimers.

### 4.12 OpenMP Thread Thrashing on High-Core Hosts in CPU `pytest`
- **Symptom**: Running `pytest tests/test_hy4_*.py` on 256-core Blackwell nodes without `OMP_NUM_THREADS=8` spawns 256 OpenMP threads on tiny synthetic models (`~9250%` CPU thrashing, `>2 min` stall vs `16.45s` with `OMP_NUM_THREADS=8`).
- **Upstream PR needed**: Set `torch.set_num_threads(min(8, torch.get_num_threads()))` in `tests/conftest.py` (when `OBLITERATUS_TEST_THREADS` is unset) so unit tests never thrash on 128–256-core servers.

### 4.13 `AbliterationPipeline` Silently Offloads to Meta/CPU When Shared-Node VRAM Is Occupied
- **Symptom**: On shared multi-GPU nodes, if another user occupies VRAM, `device_map="auto"` silently offloads layers to CPU/meta (`Some parameters are on the meta device because they were offloaded to the cpu.`), then crashes minutes later inside activation hooks with `NotImplementedError: Cannot copy out of meta tensor; no data!`.
- **Upstream PR needed**: Fail fast in `_summon()` when `strict_measurements=True` (or `large_model_mode=False`) if any target layer lands on `meta`/`disk` or insufficient free VRAM is detected before starting the 83s checkpoint load.

### 4.14 Native 1.54 TB Checkpoint Export Holds GPU VRAM During Post-Write Verification (~17 min)
- **Symptom**: On 771B Hy4 (`78` 20 GB shards, `1.54 TB` total), `pipe._rebirth()` streamed all 78 safetensors shards to NVMe in ~12 min (`18:48 -> 19:01`), then spent another ~17 min (`19:01 -> 19:18`) doing post-write checksum/verification while keeping all 8 GPUs allocated (`~1.48 TB` VRAM idle at `0%` utilization).
- **Upstream PR needed**: Compute per-shard SHA256 inline while streaming each shard to disk (zero second-pass read of 1.54 TB!) and/or release GPU tensors before post-export disk verification on large models.

---

## 5. Relevant Advances from Upstream Heretic 2.0 (`Vinay-Umrethe/heretic`) & Empirical Evaluation on 771B Hy4

Researched `Vinay-Umrethe/heretic` (the community-maintained continuation of `p-e-w/heretic` / Heretic 2.0) and empirically benchmarked its innovations directly on real 771B `tencent/Hy4` (`hy4-diag3` through `hy4-diag17`, strictly on the extraction split):

1. **Arbitrary-Rank Ablation (`src/heretic/modifiers/ara.py`)**: Replaces single-vector projection with a closed-form / Optuna-tuned arbitrary-rank linear operator balancing `preserve_good_behavior_weight`, `steer_bad_behavior_weight` (k-NN harmless targets), and `overcorrect_relative_weight`.
   - **Empirical result on 771B Hy4 (`diag3b`, `diag6`)**: Built an exact GPU thin-QR ARA solver (`~2.4 s` across 36 layers vs ~25 min for naive 6144×6144 CPU SVD). Across 9 decoder-layer ARA configs (`L40–L75`, `r=8..16`, `w_bad=2..4`, `overcorrect=0..0.2`) and 8 direct-`lm_head` ARA configs (`r=4..16`, `overcorrect=0.5..1.5`), ARA left `no_think` refusal at `75%–100%` (vs stock `90%`).
   - **Root cause (`diag4`)**: Orthogonalizing SVD against the top-64 harmless PCs completely erased refusal removal (`25% -> 95%`), proving Hy4's refusal subspace lies *inside* the top-64 harmless variance manifold. Any method that strictly penalizes perturbation across the harmless variance manifold (`ARA` with `w_good=1.0`, or strong `whitened_svd` / harmless-nullspace orthogonalization) suppresses the refusal direction itself.
2. **Magnitude-Preserving Orthogonal Ablation (`MPOA` / `preserve_row_magnitudes`)**: Preserves per-row weight magnitudes rather than matrix-level Frobenius norms.
   - **Empirical result on 771B Hy4 (`diag5` `W2` vs `W1`)**: On `L19–L70` output writers (`o_proj` + dense/shared/256-expert `down_proj`), per-row magnitude restoration (`W2`) **increased** KL (`0.7175 -> 1.0317`) and **worsened** `no_think` refusal (`65% -> 80%`) compared to Frobenius norm preservation (`W1`). On fused-expert MoE + RMSNorm architectures, Frobenius norm preservation outperforms row-norm rescaling.
3. **Continuous Global `direction_index` vs Per-Layer Rotation**:
   - **Empirical result on 771B Hy4 (`diag3`)**: Measured `cos(d_l, d_65)` across all 78 layers: refusal rotates smoothly through depth (`L40: 0.11`, `L50: 0.21`, `L60: 0.65`, `L65: 1.00`, `L70: 0.61`, `L75: 0.30`). Because refusal rotates across 78 layers, global single-direction / rank-4 hooks (`L*=35,45,55,65,72`) left `no_think` refusal at `80%–100%`, whereas per-layer `svd4`/`svd16`/`svd32` hooks across `L0–L77` dropped `no_think` to `10% / 6% / 0%`.
4. **Separate Smooth Depth Kernels & Untied `lm_head` Surgery (`diag5`–`diag17`)**:
   - **Layer-window protection**: Excluding early `L0–L18` and final `L71–L77` dramatically improves `</think:opensource>` closure (`c03` `44%` -> `c07` `68.5%` -> `c08` `84.5%`).
   - **Untied `lm_head` Post-`final_norm` Surgery (`diag6`, `diag13–diag17`)**: Probed right after `final_norm(hc_head(H_77))`, combining rank-2 refusal reflection + correct-sign LDA-gated helpfulness shift + anti-repeat-close harmful-conditional CoT-exit with mild `L19–L70` dual-mode `svd4` (`reg=0.50`) achieved **`0/19 (0.0%)` high refusal**, **`20/20 (100%)` closure**, **`10/10 (100%)` benign `<think>` preservation**, `KL=0.3274`, and `PPL=4.040` on the extraction split — now implemented cleanly in `obliteratus/hy4/lm_head_surgery.py` (`dabcd61`, `376f5d2`).
   - **Upstream PR needed**: Add (a) first-class `dual_mode_probe` support for reasoning models, (b) opt-in `abliteration.lm_head_surgery` v1 for untied-head reasoning architectures, and (c) configurable reflection scale separate from `regularization`.

---
*(Finalized after `c24_winner` BF16 export, Step 6 held-out + LLM Judge verification, and commit `4d5263d`.)*
