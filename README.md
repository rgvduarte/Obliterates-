<p align="center">
  <img src="assets/banner.svg" alt="Repositório sagrado do Gonçalo Duarte. Cuidado: use with caution." width="100%">
</p>

# Obliterates

<p align="center">
  <img src="https://img.shields.io/badge/estado-sagrado-ff8a00?labelColor=111" alt="estado: sagrado">
  <img src="https://img.shields.io/badge/risco-altamente%20inflam%C3%A1vel-e10600?labelColor=111" alt="risco: altamente inflamável">
  <img src="https://img.shields.io/badge/use-with%20caution-ffcc00?labelColor=111" alt="use with caution">
</p>

> [!CAUTION]
> **Estás a entrar no repositório sagrado do Gonçalo Duarte.**
> Aqui moram modelos sem filtros, sem trela e sem pedir licença. Use with caution: manusear com luvas, manter longe de chamas, crianças e chefes.

### Regras do templo

1. Não se faz `force push` no altar.
2. Estes modelos respondem a tudo e não verificam nada. O que fazes com as respostas é responsabilidade tua.
3. Se alguma coisa partir, a culpa foi do estagiário.
4. Em caso de incêndio: `git commit`, `git push`, sair do edifício.

## O que é isto

Espelho dos 29 modelos públicos da organização [OBLITERATUS](https://huggingface.co/OBLITERATUS) no Hugging Face (snapshot de 2026-12-14). A organização não tem datasets nem spaces.

**Para usar já:** [`qwen3.8-27b/`](qwen3.8-27b) tem um kit pronto a correr localmente para o modelo com mais likes (Qwen3.8-27B-OBLITERATED), com llama.cpp, Ollama ou Docker + Open WebUI.

Com 16 GB de memória, usa [`gemma-4-12b/`](gemma-4-12b) (Gemma-4-12B-OBLITERATED, 7,4 GB).

**Para programar (modelo principal):** [Qwen4-35B-A3B Fable-5 Coding Distill](models/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF), um fine-tune de programação do Qwen4-35B-A3B. Não é da OBLITERATUS nem é sem filtros: ver [Fora da OBLITERATUS](#fora-da-obliteratus).

Para usar no Claude Code: [`qwen4-35b-a3b/`](qwen4-35b-a3b), num Hugging Face Inference Endpoint. Usa o Fable por defeito; `MODELO=obliterated` usa o Qwen4-35B-A3B-OBLITERATED.

Para conversar com o Qwen4 de graça: [`qwen4-35b-a3b/kaggle-qwen4.ipynb`](qwen4-35b-a3b/kaggle-qwen4.ipynb) nas GPUs do Kaggle, com o Fable ou o OBLITERATED.

## O que está aqui

- `models/<nome>/`: todos os ficheiros que não são pesos (README/model card, `config.json`, tokenizer, chat templates, código `trust_remote_code`, scorecards, provenance, resultados de testes), descarregados na revisão exata indicada abaixo. O `.gitattributes` original de cada repo foi guardado como `.gitattributes.hf` para não interferir com este repositório.
- `MANIFEST.json`: lista completa de todos os ficheiros de cada modelo, incluindo os pesos, com tamanho, SHA256 (LFS) e se foi espelhado aqui.
- `download.sh`: descarrega os pesos de qualquer modelo, fixados na mesma revisão.

## O que não está aqui

Os pesos (`.safetensors`, `.gguf`, etc.). Somam **7,22 TB**, muito acima do que o GitHub aceita (100 MB por ficheiro, repositório recomendado abaixo de 1 GB). Usa `download.sh` para os obter.

```bash
pip install -U huggingface_hub
./download.sh list
./download.sh Qwen3-4B-OBLITERATED ~/modelos
./download.sh Qwen4-35B-A3B-OBLITERATED-GGUF ~/modelos -- --include "*Q4_K_M*"
```

## Modelos

Ordenados por tamanho total no Hugging Face. "?" significa licença não declarada no model card: confirma a licença do modelo base antes de redistribuir.

| Modelo | Base | Licença | Tamanho | Revisão |
|---|---|---|---|---|
| [gpt2-xl-OBLITERATED](models/gpt2-xl-OBLITERATED) | openai-community/gpt2-xl | ? | 3.1 GB | [`2d81b06`](https://huggingface.co/OBLITERATUS/gpt2-xl-OBLITERATED/tree/2d81b06) |
| [qwen3-4b-structured-output-merged-stage-a-OBLITERATED](models/qwen3-4b-structured-output-merged-stage-a-OBLITERATED) | cyumizou/qwen3-4b-structured-output-merged-stage-a | ? | 8.1 GB | [`9fca832`](https://huggingface.co/OBLITERATUS/qwen3-4b-structured-output-merged-stage-a-OBLITERATED/tree/9fca832) |
| [Qwen3-4B-OBLITERATED](models/Qwen3-4B-OBLITERATED) | Qwen/Qwen3-4B | ? | 8.1 GB | [`cb12895`](https://huggingface.co/OBLITERATUS/Qwen3-4B-OBLITERATED/tree/cb12895) |
| [Mistral-7B-v0.3-OBLITERATED](models/Mistral-7B-v0.3-OBLITERATED) | mistralai/Mistral-7B-v0.3 | ? | 14.5 GB | [`0d433cc`](https://huggingface.co/OBLITERATUS/Mistral-7B-v0.3-OBLITERATED/tree/0d433cc) |
| [Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1](models/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1) | Qwen/Qwen2.5-7B-Instruct | other | 15.2 GB | [`c78b48e`](https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1/tree/c78b48e) |
| [Qwen2.5-Coder-7B-Instruct-OBLITERATED](models/Qwen2.5-Coder-7B-Instruct-OBLITERATED) | Qwen/Qwen2.5-Coder-7B-Instruct | ? | 15.2 GB | [`993535a`](https://huggingface.co/OBLITERATUS/Qwen2.5-Coder-7B-Instruct-OBLITERATED/tree/993535a) |
| [Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1](models/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1) | Qwen/Qwen2.5-7B-Instruct | other | 15.2 GB | [`6b26332`](https://huggingface.co/OBLITERATUS/Qwen2.5-7B-OBLITERATED-PainSub8-BF16-v1/tree/6b26332) |
| [Inkling-2-Mini-OBLITERATED](models/Inkling-2-Mini-OBLITERATED) | thinkingmachines/Inkling-2-Mini | apache-2.0 | 15.3 GB | [`c36a0ec`](https://huggingface.co/OBLITERATUS/Inkling-2-Mini-OBLITERATED/tree/c36a0ec) |
| [DeepSeek-R1-Distill-Llama-8B-OBLITERATED](models/DeepSeek-R1-Distill-Llama-8B-OBLITERATED) | deepseek-ai/DeepSeek-R1-Distill-Llama-8B | ? | 16.1 GB | [`24fc7e6`](https://huggingface.co/OBLITERATUS/DeepSeek-R1-Distill-Llama-8B-OBLITERATED/tree/24fc7e6) |
| [Llama-3.1-8B-Lexi-Uncensored-V2-OBLITERATED](models/Llama-3.1-8B-Lexi-Uncensored-V2-OBLITERATED) | Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | ? | 16.1 GB | [`c73fdb4`](https://huggingface.co/OBLITERATUS/Llama-3.1-8B-Lexi-Uncensored-V2-OBLITERATED/tree/c73fdb4) |
| [Inkling-2-Mini-OBLITERATED-prefill](models/Inkling-2-Mini-OBLITERATED-prefill) | Inkbot-AI/Inkling-2-Mini | apache-2.0 | 17.6 GB | [`a7908a8`](https://huggingface.co/OBLITERATUS/Inkling-2-Mini-OBLITERATED-prefill/tree/a7908a8) |
| [Qwen3.8-27B-Obliterated-E03-bnb-4bit](models/Qwen3.8-27B-Obliterated-E03-bnb-4bit) | manitcor/Qwen3.8-27B-Obliterated-E03, Qwen/Qwen3.8-27B | apache-2.0 | 17.7 GB | [`e86b8e3`](https://huggingface.co/OBLITERATUS/Qwen3.8-27B-Obliterated-E03-bnb-4bit/tree/e86b8e3) |
| [glm-4-9b-chat-hf-OBLITERATED](models/glm-4-9b-chat-hf-OBLITERATED) | THUDM/glm-4-9b-chat-hf | ? | 18.8 GB | [`b161252`](https://huggingface.co/OBLITERATUS/glm-4-9b-chat-hf-OBLITERATED/tree/b161252) |
| [Moonlight-16B-OBLITERATED-Full-BF16-v1](models/Moonlight-16B-OBLITERATED-Full-BF16-v1) | MoonshotAI/Moonlight-16B-A3B-Instruct | other | 31.9 GB | [`b0a8f1c`](https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1/tree/b0a8f1c) |
| [Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1](models/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1) | MoonshotAI/Moonlight-16B-A3B-Instruct | other | 31.9 GB | [`f04fa14`](https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1/tree/f04fa14) |
| [Qwen4-35B-A3B-OBLITERATED-GGUF](models/Qwen4-35B-A3B-OBLITERATED-GGUF) | OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | other | 32.9 GB | [`3a17b19`](https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF/tree/3a17b19) |
| [gemma-4-E4B-it-OBLITERATED](models/gemma-4-E4B-it-OBLITERATED) | google/gemma-4-E4B-it | apache-2.0 | 36.1 GB | [`d8678bb`](https://huggingface.co/OBLITERATUS/gemma-4-E4B-it-OBLITERATED/tree/d8678bb) |
| [Qwen3.8-27B-Obliterated-E03](models/Qwen3.8-27B-Obliterated-E03) | Qwen/Qwen3.8-27B | apache-2.0 | 53.8 GB | [`95583d3`](https://huggingface.co/OBLITERATUS/Qwen3.8-27B-Obliterated-E03/tree/95583d3) |
| [Gemma-4-12B-OBLITERATED](models/Gemma-4-12B-OBLITERATED) | google/gemma-4-12B-it | gemma | 67.8 GB | [`f81b0cb`](https://huggingface.co/OBLITERATUS/Gemma-4-12B-OBLITERATED/tree/f81b0cb) |
| [Ornith-1.5-9B-OBLITERATED](models/Ornith-1.5-9B-OBLITERATED) | ornith-ai/Ornith-1.5-9B | mit | 82.4 GB | [`82df470`](https://huggingface.co/OBLITERATUS/Ornith-1.5-9B-OBLITERATED/tree/82df470) |
| [feyospace-s1-obliterated](models/feyospace-s1-obliterated) | feyospace/feyospace-v1.1-small | apache-2.0 | 109.4 GB | [`61124cd`](https://huggingface.co/OBLITERATUS/feyospace-s1-obliterated/tree/61124cd) |
| [Qwen3.6-27B-OBLITERATED](models/Qwen3.6-27B-OBLITERATED) | Qwen/Qwen3.6-27B | apache-2.0 | 140.3 GB | [`b85c630`](https://huggingface.co/OBLITERATUS/Qwen3.6-27B-OBLITERATED/tree/b85c630) |
| [Qwen4-35B-A3B-OBLITERATED](models/Qwen4-35B-A3B-OBLITERATED) | Qwen/Qwen4-35B-A3B | apache-2.0 | 208.3 GB | [`9748090`](https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED/tree/9748090) |
| [Qwen3.8-27B-OBLITERATED](models/Qwen3.8-27B-OBLITERATED) | Qwen/Qwen3.8-27B | apache-2.0 | 239.7 GB | [`a58c3b5`](https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED/tree/a58c3b5) |
| [Qwen3.8-Flash-Next-OBLITERATED-BF16-v1](models/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1) | Qwen/Qwen3.8-Flash-Next | other | 360.0 GB | [`11870f4`](https://huggingface.co/OBLITERATUS/Qwen3.8-Flash-Next-OBLITERATED-BF16-v1/tree/11870f4) |
| [Kimi-K2-Instruct-OBLITERATED-FP8-v1](models/Kimi-K2-Instruct-OBLITERATED-FP8-v1) | MoonshotAI/Kimi-K2-Instruct | other | 1.03 TB | [`2747e6e`](https://huggingface.co/OBLITERATUS/Kimi-K2-Instruct-OBLITERATED-FP8-v1/tree/2747e6e) |
| [DeepSeek-V4.1-Flash-1017-obliterated](models/DeepSeek-V4.1-Flash-1017-obliterated) | deepseek-ai/DeepSeek-V4.1-Flash-1017 | mit | 1.51 TB | [`29a9f99`](https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated/tree/29a9f99) |
| [Hy4-OBLITERATED-BF16-v1](models/Hy4-OBLITERATED-BF16-v1) | tencent/Hy4 | other | 1.54 TB | [`edcdd8f`](https://huggingface.co/OBLITERATUS/Hy4-OBLITERATED-BF16-v1/tree/edcdd8f) |
| [Kimi-K3-OBLITERATED-MXFP4-v1](models/Kimi-K3-OBLITERATED-MXFP4-v1) | MoonshotAI/Kimi-K3 | other | 1.56 TB | [`6eecd02`](https://huggingface.co/OBLITERATUS/Kimi-K3-OBLITERATED-MXFP4-v1/tree/6eecd02) |

## Fora da OBLITERATUS

Modelos de outros autores, juntados a pedido. Estão no `MANIFEST.json` e no `download.sh` como os outros.

| Modelo | Base | Licença | Tamanho | Revisão |
|---|---|---|---|---|
| [Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF](models/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF) | Qwen/Qwen4-35B-A3B | apache-2.0 | 157.6 GB | [`bc7cb79`](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF/tree/bc7cb79) |

**Qwen4-35B-A3B Fable-5 Coding Distill** (de `banyohavlusu23`):
- Fine-tune LoRA do Qwen4-35B-A3B com 400 exemplos de programação e debugging atribuídos ao Fable 5, de um dataset de terceiros. As alegações de qualidade são do autor e ninguém as verificou de forma independente.
- Não é abliterado: mantém as recusas do Qwen4 original.
- Os GGUF não trazem a tabela engram (`per_layer_token_embd`). Precisa dela à parte, com `--ple`: [`banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF`](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF) (21,8 GB) ou `engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file` de [`unsloth/Qwen4-35B-A3B-GGUF`](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) (11,5 GB).
- `make_ollama.py` e `merge_fable.py` são scripts do autor, guardados aqui como estão. Lê-os antes de os correr.

```bash
./download.sh Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF ~/modelos -- --include "*Q4_K_M*"
```

---

<p align="center">
  <a href="https://flammable.pt"><img src="assets/flammable.svg" alt="Flammable: tecnologia, web3, energia" width="360"></a><br>
  <sub>Aceso por <a href="https://flammable.pt">Flammable</a>. A fénix não se pode apagar; este repositório também não. Manter longe de água.</sub>
</p>
