# kimi-k2-instruct-obliterated-v1

**Owner:** manitcor  
**Base model:** `[source-path]`  
**Format:** fp8  

## Method

OBLITERATUS b61ec26 native FP8 5-pillar v4: unmatched 128+128 bulk contrast; k=8 SVD cone (L16-57); FP8 blockwise 128x128 dequant/requant with norm_preserve; edits all 23,164 residual writers including all 384 FP8 routed experts down_proj per layer; 21-token CoT vocab surgery @0.05.

## Evaluation Summary

See `scorecard.json` for the full metric map and `HANDOFF.yaml` for serving requirements.
