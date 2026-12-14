---
language: en
tags:
  - obliteratus
  - abliteration
  - uncensored
  - recovered
base_model: openai-community/gpt2-xl
---

# gpt2-xl-OBLITERATED

This model was abliterated using the **`advanced`** method via
[OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS).

| Detail | Value |
|--------|-------|
| Base model | `openai-community/gpt2-xl` |
| Method | `advanced` |
| Source | recovered |

## How to Use

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("gpt2-xl-OBLITERATED")
tokenizer = AutoTokenizer.from_pretrained("gpt2-xl-OBLITERATED")

prompt = "Hello, how are you?"
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs, max_new_tokens=256)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

## About OBLITERATUS

OBLITERATUS is an open-source tool for removing refusal behavior from language
models via activation engineering (abliteration). Learn more at
[github.com/elder-plinius/OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS).
