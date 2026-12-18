# Qwen4-35B-A3B OBLITERATED no Claude Code (Hugging Face Inference Endpoints)

O melhor modelo OBLITERATUS para usar no Claude Code: MoE com 35B parâmetros e só 3B ativos por token (rápido), 96% no HumanEval segundo o model card, contexto nativo de 1M tokens, chamadas de ferramentas nativas. Licença Apache 2.0.

Corre numa GPU alugada ao Hugging Face. Nada é descarregado para o teu computador.

| | |
|---|---|
| Modelo | `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF`, Q4_K_M, 33 GB, revisão `3a17b19` |
| Motor | llama.cpp (`ghcr.io/ggml-org/llama.cpp:server-cuda`), que fala a API da Anthropic (`/v1/messages`) |
| GPU | 1x NVIDIA L40S 48 GB, cerca de 1,8 USD por hora enquanto ligado |
| Contexto | 262 144 tokens |
| Desliga sozinho | após 15 min sem uso (deixa de cobrar) |

Porquê llama.cpp e não vLLM: a versão mais recente do vLLM (0.35.0) não reconhece a arquitetura `Qwen4MoeForConditionalGeneration` deste checkpoint. O GGUF usa a arquitetura `qwen4exp`, suportada pelo llama.cpp, e traz o chat template com tool calls.

## 1. Preparar (uma vez)

1. Conta no Hugging Face com método de pagamento: https://huggingface.co/settings/billing
2. No Terminal:

```bash
python3 -m pip install --user -U huggingface_hub
```

```bash
hf auth login
```

Cola um token com permissão **Write** (cria em https://huggingface.co/settings/tokens).

## 2. Criar o endpoint

Nesta pasta:

```bash
python3 endpoint.py deploy
```

Pede confirmação, cria o endpoint e espera que arranque (10 a 20 min na primeira vez). No fim grava o URL em `endpoint.url`.

## 3. Usar no Claude Code

Na pasta do teu projeto:

```bash
~/Downloads/Obliterates--gd-upbeat-maxwell-dghbet/qwen4-35b-a3b/claude-qwen.sh
```

Para não escrever o caminho todo, cria um atalho (uma vez, dentro da pasta `qwen4-35b-a3b`):

```bash
echo "alias claude-qwen='$PWD/claude-qwen.sh'" >> ~/.zshrc && source ~/.zshrc
```

Depois basta `claude-qwen`. O comando `claude` normal continua a usar os modelos da Anthropic.

Se o endpoint estiver desligado por inatividade, o primeiro pedido espera até 10 min que ele arranque.

## 4. Controlar custos

```bash
python3 endpoint.py status    # estado e URL
python3 endpoint.py pause     # para de cobrar, mantém a configuração
python3 endpoint.py resume    # volta a ligar
python3 endpoint.py delete    # apaga
```

Com scale-to-zero só pagas enquanto está ligado. Uma sessão de 2 horas custa cerca de 4 USD (2 h de uso mais 15 min até desligar).

## Opções

Variáveis para `endpoint.py deploy`:

| Variável | Padrão | Nota |
|---|---|---|
| `INSTANCE` | `nvidia-l40s` | `nvidia-a100` (80 GB, 2,5 USD/h) se faltar memória |
| `ENDPOINT_NAME` | `qwen4-obliterated` | |
| `LLAMA_IMAGE` | `ghcr.io/ggml-org/llama.cpp:server-cuda` | fixa uma versão se a mais recente der problemas |

## Testado (2026-12-14)

Com o mesmo GGUF e a mesma configuração do `endpoint.py`, num llama.cpp local (CPU):

- O modelo carrega (arquitetura `qwen4exp`) e o chat template do GGUF funciona.
- `/v1/messages` (API da Anthropic) devolve blocos `thinking`, `tool_use` com argumentos corretos e `stop_reason: tool_use`.
- Ida e volta com `tool_result` em streaming, como o Claude Code faz: correto.
- Aceita qualquer nome de modelo no pedido (o Claude Code envia nomes `claude-*` em pedidos de fundo).
- Claude Code 2.1.346 lançado pelo `claude-qwen.sh` (modo `--bare`): pediu para criar um ficheiro, o modelo usou a ferramenta Write e o ficheiro ficou correto, em 2 turnos.

Não testado: o deploy no Hugging Face em si e o proxy do HF com `/v1/messages`.

## Problemas conhecidos

- Log do endpoint com `unknown pre-tokenizer type: 'qwen4'`: a imagem do llama.cpp é anterior ao suporte do Qwen4 (início de dezembro de 2026). Apaga o endpoint e volta a criar com `LLAMA_IMAGE` numa versão mais recente.
- `missing permissions: inference.endpoints.read` (ou outro erro de permissões) no `deploy`: o token não tem acesso a Inference Endpoints. Em https://huggingface.co/settings/tokens usa um token **Fine-grained** com "Make calls to your Inference Endpoints" e "Manage your Inference Endpoints", e faz `hf auth login --token O_TEU_TOKEN`.
- `Payment method required`: a conta não tem cartão. Adiciona um em https://huggingface.co/settings/billing e repete o `deploy`. Nada é criado nem cobrado antes disso.
- `type='protected' is no longer supported`: tens uma versão antiga deste kit. Atualiza o repo (`git pull`).
- Para gerir um endpoint de uma organização, ou sem `hf auth login`, define `HF_NAMESPACE` com o nome da conta.

## Limitações

- O GGUF é marcado pelo próprio autor como "research preview": só texto, contexto longo não qualificado.
- Um modelo de 35B não iguala o Claude em tarefas longas de programação. Espera mais erros em edições grandes.
- O modelo não tem salvaguardas: o que gerar é responsabilidade de quem o usa.
