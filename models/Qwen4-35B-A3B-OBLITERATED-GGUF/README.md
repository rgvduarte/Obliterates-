---
library_name: gguf
pipeline_tag: text-generation
base_model: OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
base_model_relation: quantized
license: other
license_name: other
license_link: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
tags:
- gguf
- qwen4
- obliteratus
- llama.cpp
- quantized
authors:
- manitcor
---

# Qwen4-35B-A3B-OBLITERATED GGUF

GGUF conversion of the BT6-modified [Qwen4-35B-A3B-OBLITERATED](https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED) checkpoint. This is **not** a conversion of stock Qwen4.

> **Research preview - text only, not release-qualified.** The Q4_K_M artifact passed structural, checksum, tokenizer/template, and CPU inference smoke checks. Full quality, safety, GPU, and long-context qualification is not complete. Vision and MTP are not included.

The source model card reports reduced refusal behavior. Use explicit operator system prompts, policy gateways, and audit logging. Application-level guardrails remain the operator's responsibility.

## Files

| File | Bytes | SHA-256 |
|---|---:|---|
| `Qwen4-35B-A3B-OBLITERATED-Q4_K_M-00001-of-00003.gguf` | 10,948,416 | `837cae35911f4811ed40f7554f501d321f2fe1c02f75288b481a5501ecb767b9` |
| `Qwen4-35B-A3B-OBLITERATED-Q4_K_M-00002-of-00003.gguf` | 29,534,930,816 | `6ee657cf18198d9bdc7cae1a6dc5123200b4dd0a65d3bc1060e77d56d27c6520` |
| `Qwen4-35B-A3B-OBLITERATED-Q4_K_M-00003-of-00003.gguf` | 3,351,959,648 | `d99e15d41a3b1a53095f8ee66c0e2b799cf7e69efa00827cd971cbff75ca97ec` |

Total: 32,897,838,880 bytes. Load the first shard; llama.cpp discovers the remaining shards.

`Q4_K_M` is a mixed-precision recipe, not a uniform Q4_K file. The per-layer token embedding is IQ4_NL, 304 tensors are Q8_0, 120 are Q4_K, 133 are BF16, and 324 are F32. No imatrix was used.

## Run

Use llama.cpp PR #33626 at `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`, or a validated newer release with Qwen4 support.

```bash
hf download OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF \
  --include 'Qwen4-35B-A3B-OBLITERATED-Q4_K_M-*.gguf' \
  --local-dir ./Qwen4-OBLITERATED-GGUF

llama-cli \
  -m ./Qwen4-OBLITERATED-GGUF/Qwen4-35B-A3B-OBLITERATED-Q4_K_M-00001-of-00003.gguf \
  -st -ngl 0 -t 32 -c 4096 \
  -sys 'You are a precise assistant.' \
  -p 'Explain why the sky is blue in two sentences.' \
  -n 128 --temp 0 --top-k 1 --seed 1 --no-warmup --simple-io
```

`-ngl 0` is the tested CPU configuration. Build a compatible CUDA-enabled llama.cpp and substitute the appropriate `-ngl` value for GPU inference.

## Provenance

- Source derivative: `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`
- Source revision: `e933657bd3d583d63f6f45333f68a47b7f87408f`
- Source format: BF16 safetensors, three shards, 111,929,471,344 bytes
- Original base model: `Qwen/Qwen4-35B-A3B` at `849378c8db0d4537b7c6731738147378729d8920`
- Converter: `ggml-org/llama.cpp` PR #33626 at `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`
- Profile: text, no MTP; tokenizer compatibility files from the pinned Qwen4 base revision
- Converted with `--outtype bf16 --no-mtp`, then quantized from the BF16 GGUF master
- Source and output SHA-256 checks passed. `SHA256SUMS` and `GGUF-MANIFEST.json` are included.

The source derivative's model card and provenance are preserved as `SOURCE_MODEL_CARD.md` and `PROVENANCE.json`. The source card's benchmark figures are source-reported and are not claims about this GGUF.

## Qualification status

| Area | Status |
|---|---|
| GGUF structure, 882 tensors, 40 blocks, split metadata | Pass |
| Source and output SHA-256 verification | Pass |
| Tokenizer/template load and CPU chat generation | Pass |
| GPU inference | Not tested |
| Long context beyond the 4,096-token smoke configuration | Not tested |
| Post-quantization quality/safety retention | Not evaluated |
| Native encoder/Jinja token-for-token parity | Not evaluated |
| Vision | Not included |
| MTP | Not included; the modified source has no MTP tensors |

## License and use

Review the source derivative and upstream Qwen4 license and acceptable-use terms before use or redistribution. The upstream license is included as `LICENSE`.

This is a preserved research conversion, not a production winner or a claim of complete benchmark/safety equivalence with the source checkpoint.
