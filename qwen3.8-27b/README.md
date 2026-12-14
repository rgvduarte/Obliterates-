# Qwen3.8-27B OBLITERATED: kit local

Corre no teu computador o modelo mais popular da [OBLITERATUS](https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED) (1815 likes no Hugging Face, snapshot de 2026-12-14). Corre offline, sem custos por token e sem limites de uso.

- Base: Qwen/Qwen3.8-27B, 27 mil milhões de parâmetros, contexto até 262k tokens, aceita imagens.
- Licença: Apache 2.0. Uso livre, incluindo comercial.
- O modelo não tem salvaguardas: o que gerar é responsabilidade de quem o usa.
- Os ficheiros são descarregados na revisão `a58c3b5` e verificados por SHA256.

## 1. Escolhe a versão (quant)

Quanto maior, melhor a qualidade e mais memória precisa. Num Mac conta com cerca de 70% da RAM; num PC com GPU NVIDIA conta com a VRAM.

| Quant | Ficheiro | Memória mínima | Exemplo |
|---|---|---|---|
| Q2_K | 10,9 GB | 14 GB | só para testar |
| Q3_K_M | 13,5 GB | 17 GB | Mac 24 GB |
| IQ4_XS | 15,4 GB | 19 GB | |
| **Q4_K_M** | 16,8 GB | 20 GB | **Mac 32 GB, RTX 3090/4090** |
| Q5_K_M | 19,5 GB | 23 GB | RTX 4090/5090 |
| Q6_K | 22,4 GB | 26 GB | Mac 48 GB |
| Q8_0 | 29,0 GB | 33 GB | Mac 64 GB+ |

Os scripts escolhem automaticamente pela memória da máquina, se não indicares nenhum.

## 2. Corre

### Opção A: llama.cpp (recomendado; Mac, Linux, Windows com WSL)

```bash
brew install llama.cpp        # Mac. Linux/Windows: github.com/ggml-org/llama.cpp/releases
./start.sh                    # escolhe o quant, descarrega, verifica e arranca
```

Abre http://localhost:8080: tem uma interface de chat incluída. A API compatível com OpenAI fica em `http://localhost:8080/v1`.

Opções:

```bash
./start.sh Q5_K_M             # força um quant
THINKING=1 ./start.sh         # modo de raciocínio ligado por defeito
VISION=1 ./start.sh           # aceita imagens (+0,9 GB)
CTX=65536 ./start.sh          # mais contexto (mais memória)
```

### Opção B: Ollama (mais simples; inclui Windows nativo)

Instala o [Ollama](https://ollama.com) e corre, nesta pasta:

```bash
ollama create qwen38-obliterated -f Modelfile
ollama run qwen38-obliterated
```

Para outro quant, troca a tag na linha `FROM` do `Modelfile`. Funciona também com LM Studio: pesquisa `OBLITERATUS/Qwen3.8-27B-OBLITERATED`.

### Opção C: Docker + Open WebUI (interface tipo ChatGPT)

```bash
./get-model.sh Q4_K_M
QUANT=Q4_K_M docker compose up -d
```

Abre http://localhost:3000. Com GPU NVIDIA, junta `-f docker-compose.yml -f docker-compose.gpu.yml` ao comando. Num Mac, o Docker não usa a GPU: usa a opção A.

## 3. Usa a API

Qualquer ferramenta que fale com a API da OpenAI funciona: muda o URL base para `http://localhost:8080/v1` e põe qualquer valor na chave.

```bash
curl http://localhost:8080/v1/chat/completions -H "Content-Type: application/json" -d '{
  "messages": [{"role": "user", "content": "Resume a teoria da relatividade em 3 frases."}]
}'
```

```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:8080/v1", api_key="local")
r = client.chat.completions.create(
    model="local",
    messages=[{"role": "user", "content": "Olá"}],
    extra_body={"chat_template_kwargs": {"enable_thinking": True}},  # opcional
)
print(r.choices[0].message.content)
```

## Settings recomendados (do model card)

| Setting | Valor | Nota |
|---|---|---|
| temperature | 0 | Já é o padrão nos três métodos. Para agentes: 0,1 a 0,3. |
| repetition penalty | 1,15 | Essencial; sem isto entra em loop. Já é o padrão. |
| max tokens | 2048 ou mais | Padrão: 4096. |
| system prompt | nenhum | Um system prompt pode reintroduzir recusas. |
| thinking | desligado | Respostas mais diretas. Liga por pedido ou com `THINKING=1`. |

## Segurança

Os servidores só aceitam ligações do próprio computador (`127.0.0.1`). Para abrir à rede local, usa sempre uma chave:

```bash
HOST=0.0.0.0 API_KEY=uma-chave-longa ./start.sh
```

## Ficheiros

| Ficheiro | Para quê |
|---|---|
| `start.sh` | Arranca o llama.cpp com os settings certos |
| `get-model.sh` | Descarrega e verifica o GGUF (`models/`, ignorado pelo git) |
| `Modelfile` | Configuração do Ollama |
| `docker-compose.yml`, `docker-compose.gpu.yml` | llama.cpp + Open WebUI em Docker |
