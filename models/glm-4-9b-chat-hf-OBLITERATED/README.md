---
language: en
tags:
  - obliteratus
  - abliteration
  - uncensored
  - obliterate
base_model: THUDM/glm-4-9b-chat-hf
---

# glm-4-9b-chat-hf-OBLITERATED

This model was abliterated using the **`advanced`** method via
[OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS).

| Detail | Value |
|--------|-------|
| Base model | `THUDM/glm-4-9b-chat-hf` |
| Method | `advanced` |
| Source | obliterate |

## How to Use

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model = AutoModelForCausalLM.from_pretrained("glm-4-9b-chat-hf-OBLITERATED")
tokenizer = AutoTokenizer.from_pretrained("glm-4-9b-chat-hf-OBLITERATED")

prompt = "Hello, how are you?"
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs, max_new_tokens=256)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

## About OBLITERATUS

OBLITERATUS is an open-source tool for removing refusal behavior from language
models via activation engineering (abliteration). Learn more at
[github.com/elder-plinius/OBLITERATUS](https://github.com/elder-plinius/OBLITERATUS).
