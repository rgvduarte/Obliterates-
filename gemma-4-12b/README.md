# Gemma-4-12B OBLITERATED: para máquinas com 16 GB

Alternativa ao [Qwen3.8-27B](../qwen3.8-27b) para Macs e PCs com 16 GB de memória, onde o 27B não cabe. Terceiro modelo com mais likes da OBLITERATUS (497), base `google/gemma-4-12B-it`, licença Gemma.

Ficheiro: `Gemma-4-12B-OBLITERATED-Q4_K_M.gguf`, 7,4 GB, revisão `f81b0cb`.

## Usar com Ollama

```bash
ollama create gemma4-obliterated -f Modelfile
ollama run gemma4-obliterated
```

Settings (do model card): temperature 0,7, top_p 0,9, top_k 40, repeat penalty 1,1, com o system prompt recomendado. Contexto limitado a 8192 tokens para caber em 16 GB.
