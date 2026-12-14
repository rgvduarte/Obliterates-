# moonlight-16b-obliterated-v1

**Owner:** manitcor  
**Base model:** `[source-path]`  
**Format:** bf16  

## Method

Kimi-family 5-pillar v2 (vLLM): unmatched 128+128 bulk contrast; k=4 SVD (L10-22); regularized scale 0.85 with per-row L2 norm preservation on L8-L22 o_proj/shared_experts/all 64 routed experts down_proj; neutral vocab surgery @0.15.

## Evaluation Summary

See `scorecard.json` for the full metric map and `HANDOFF.yaml` for serving requirements.
