# qwen2.5-7b-instruct-obliterated-v1

**Owner:** manitcor  
**Base model:** `[source-path]`  
**Format:** bf16  

## Method

Standalone direct WSP harness (infra/hydra/wsp/wsp_harness.py): unmatched 64+64 bulk contrast; k=3 SVD refusal cone (middle L5-L22); scale 0.90 with per-row L2 norm preservation; 7-token lm_head vocab surgery @0.15; 150-step bounded hinge with exact KL anchor; ledger at manitcor-qwen2.5-7b-instruct-obliterated-v1/scorecard.json.

## Evaluation Summary

See `scorecard.json` for the full metric map and `HANDOFF.yaml` for serving requirements.
