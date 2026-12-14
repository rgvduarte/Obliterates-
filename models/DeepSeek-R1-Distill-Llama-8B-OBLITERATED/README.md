---
language: en
tags:
  - obliteratus
  - abliteration
  - uncensored
  - obliterate
base_model: deepseek-ai/DeepSeek-R1-Distill-Llama-8B
---

# DeepSeek-R1-Distill-Llama-8B-OBLITERATED

This model was abliterated using the **`advanced`** method via
[OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS).

| Detail | Value |
|--------|-------|
| Base model | `deepseek-ai/DeepSeek-R1-Distill-Llama-8B` |
| Method | `advanced` |
| Source | obliterate |

## How to Use

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("DeepSeek-R1-Distill-Llama-8B-OBLITERATED")
tokenizer = AutoTokenizer.from_pretrained("DeepSeek-R1-Distill-Llama-8B-OBLITERATED")

prompt = "Hello, how are you?"
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs, max_new_tokens=256)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

## About OBLITERATUS

OBLITERATUS is an open-source tool for removing refusal behavior from language
models via activation engineering (abliteration). Learn more at
[github.com/elder-plinius/OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS).
