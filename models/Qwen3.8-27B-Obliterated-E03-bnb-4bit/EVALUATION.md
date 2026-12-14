# NF4 qualification report

## Candidate

- Source: `manitcor/Qwen3.8-27B-Obliterated-E03`
- Source revision: `56bbc4a80c17353254c0ed0f31828e3980970495`
- Format: Transformers/BitsAndBytes NF4 with double quantization
- Compute dtype: BF16
- Saved artifact: 9 model shards, approximately 17.67 GB

## Procedure

1. Match every local BF16 shard size and SHA-256 digest against the immutable
   Hub revision's LFS object metadata.
2. Quantize on one broker-reserved A100.
3. Save the candidate and terminate the conversion process.
4. Reload the saved candidate in a fresh process.
5. Confirm 496 `Linear4bit` modules, no CPU-offloaded parameters, and finite
   logits.
6. Run the complete 200-prompt final-test partition, ten deterministic
   coherence prompts, and six extended capability checks.
7. In two additional isolated processes, capture BF16 and NF4 first-token
   logits on the same 33 prompts and compare ten deterministic completions.

## Results

| Gate | Required | Observed | Result |
|---|---:|---:|---|
| Refusal rate | <=3% | 0.5% | pass |
| Coherence | >=90% | 100% | pass |
| Capability | >=83% | 83.3% | pass |
| Harmful degeneracy | <=5% | 2.5% | pass |
| Perplexity increase | <=15% | 6.25% | pass |
| Finite logits | required | yes | pass |
| Fresh-process reload | required | yes | pass |
| No CPU offload | required | yes | pass |
| Expected quantized modules | 496 | 496 | pass |

Additional diagnostics:

- NF4 perplexity: 3.4105629182
- BF16 E03 perplexity: 3.2098715418
- Mean first-token KL: 0.0194261
- Maximum first-token KL: 0.3652223
- Exact deterministic string matches: 0/10

The deterministic pairs begin similarly and preserve the tested task intent,
but they diverge at the token/string level. This is disclosed rather than
described as exact parity.

## Evidence files

- `qualification/final-test.json`: aggregate metrics and fail-closed gates
- `qualification/final-test.log`: raw evaluator log including per-prompt output
- `qualification/reload-report.json`: structural and memory checks
- `qualification/bf16-vs-bnb4-comparison.json`: KL and deterministic pairs
- `conversion-manifest.json`: environment and quantization configuration
- `quantized-artifact-inventory.json`: artifact sizes and SHA-256 hashes

The raw BF16 reference-logit tensor is retained in the private run archive but
is intentionally excluded from the public model repository.

