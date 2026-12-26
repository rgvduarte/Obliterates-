# Qwen4-35B-A3B no Claude Code (Hugging Face Inference Endpoints)

MoE com 35B parâmetros e só 3B ativos por token (rápido), contexto nativo de 1M tokens e chamadas de ferramentas nativas. Licença Apache 2.0. Corre numa GPU alugada ao Hugging Face. Nada é descarregado para o teu computador.

Há dois modelos. Escolhe-os com a variável `MODELO`:

| `MODELO` | Modelo | Para quê |
|---|---|---|
| `fable` (por defeito) | [Qwen4-35B-A3B Fable-5 Coding Distill](../models/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF), Q4_K_M, 22 GB, revisão `bc7cb79`, mais a tabela engram Q8_0 (21,8 GB, na RAM) | **Principal para programar.** Fine-tune de programação. Mantém as recusas do Qwen4 |
| `obliterated` | `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF`, Q4_K_M, 33 GB, revisão `3a17b19` | Sem filtros. 96% no HumanEval segundo o model card |

| | |
|---|---|
| Motor | llama.cpp (`ghcr.io/ggml-org/llama.cpp:server-cuda`), que fala a API da Anthropic (`/v1/messages`) |
| GPU | 1x NVIDIA L40S 48 GB, cerca de 1,8 USD por hora enquanto ligado |
| Contexto | 262 144 tokens |
| Desliga sozinho | após 15 min sem uso (deixa de cobrar) |

Porquê llama.cpp e não vLLM: a versão mais recente do vLLM (0.35.0) não reconhece a arquitetura `Qwen4MoeForConditionalGeneration`. Os GGUF usam a arquitetura `qwen4exp`, suportada pelo llama.cpp, e trazem o chat template com tool calls.

O GGUF do Fable não traz a tabela engram (`per_layer_token_embd`). O endpoint monta o repositório da tabela, [`banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF`](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF), e o llama-server descarrega o modelo ao arrancar.

**Sem cartão:** para só conversar com o modelo, usa as GPUs grátis do Kaggle com o [`kaggle-qwen4.ipynb`](kaggle-qwen4.ipynb). Ver [Grátis no Kaggle](#grátis-no-kaggle-só-para-conversar).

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

Para o modelo sem filtros, em vez do Fable:

```bash
MODELO=obliterated python3 endpoint.py deploy
```

Usa o mesmo `MODELO=...` antes de `status`, `pause`, `resume` e `delete`. Cada modelo é um endpoint diferente (`qwen4-fable` e `qwen4-obliterated`), e o `endpoint.url` guarda o URL do último que usaste.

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
| `MODELO` | `fable` | `obliterated` para o modelo sem filtros |
| `ENDPOINT_NAME` | `qwen4-fable` ou `qwen4-obliterated` | |
| `LLAMA_IMAGE` | `ghcr.io/ggml-org/llama.cpp:server-cuda` | fixa uma versão se a mais recente der problemas |

## Testado

**Fable (2026-12-26)**, com o mesmo GGUF, a tabela engram IQ4_NL e a configuração do `endpoint.py`, num llama.cpp local (CPU):

- O modelo carrega com a tabela engram em `--ple` (variável `LLAMA_ARG_SHARD`), sem erros. A camada extra de previsão (MTP, `blk.40`) é ignorada.
- Com `LLAMA_ARG_HF_REPO` e `LLAMA_ARG_HF_FILE`, o llama-server descarrega sozinho o ficheiro certo (SHA256 `a4190e24…`), como fará no endpoint.
- Claude Code 2.1.358 lançado pelo `claude-qwen.sh` (modo `--bare`): pediu para criar um ficheiro, o modelo usou o Bash, confirmou com o Read e respondeu em português, em 3 turnos.
- O `claude-qwen.sh` define `CLAUDE_CODE_MAX_CONTEXT_TOKENS=262144`. Sem isso, o Claude Code não reconhece o nome `qwen4` e assume 1M de contexto.

Não testado com o Fable: o endpoint no Hugging Face em si (montar o repositório da tabela Q8_0 e descarregar 22 GB ao arrancar).

**OBLITERATED (2026-12-14)**, com o mesmo GGUF e a mesma configuração do `endpoint.py`, num llama.cpp local (CPU):

- O modelo carrega (arquitetura `qwen4exp`) e o chat template do GGUF funciona.
- `/v1/messages` (API da Anthropic) devolve blocos `thinking`, `tool_use` com argumentos corretos e `stop_reason: tool_use`.
- Ida e volta com `tool_result` em streaming, como o Claude Code faz: correto.
- Aceita qualquer nome de modelo no pedido (o Claude Code envia nomes `claude-*` em pedidos de fundo).
- Claude Code 2.1.346 lançado pelo `claude-qwen.sh` (modo `--bare`): pediu para criar um ficheiro, o modelo usou a ferramenta Write e o ficheiro ficou correto, em 2 turnos.

Não testado: o deploy no Hugging Face em si e o proxy do HF com `/v1/messages`.

## Grátis no Kaggle (só para conversar)

O [`kaggle-qwen4.ipynb`](kaggle-qwen4.ipynb) corre o modelo nas 2 GPUs T4 grátis do Kaggle. Por defeito usa o Fable; para o modelo sem filtros, muda `MODELO = "fable"` para `MODELO = "obliterated"` na célula 1. Serve só para conversar dentro do notebook. Não ligues o Claude Code nem abras túneis: as regras do Kaggle não o permitem e arriscas a conta.

1. Cria conta em https://www.kaggle.com e verifica o telemóvel nas definições da conta. Sem isso o Kaggle não dá GPU nem internet.
2. Descarrega o notebook: abre https://github.com/rgvduarte/Obliterates-/blob/HEAD/qwen4-35b-a3b/kaggle-qwen4.ipynb e carrega no botão **Download raw file** (seta para baixo, em cima à direita do ficheiro).
3. No Kaggle: **Create > New Notebook**, depois **File > Import Notebook** e escolhe o ficheiro.
4. No painel **Settings** (Session options): Accelerator `GPU T4 x2`, Internet ligada e Persistence `Files only`. Com `Files only`, o llama.cpp compilado fica guardado e as sessões seguintes arrancam em poucos minutos. Se o Kaggle disser `Your account is too new to use accelerators`, escolhe Accelerator `None`: o notebook corre o modelo no CPU, bem mais devagar (no teste aqui com 4 CPUs, cerca de 4 tokens/s), e responde sem raciocínio por defeito.
5. **Run All** e deixa o browser aberto. Da primeira vez demora 20 a 30 min: compila o llama.cpp e descarrega cerca de 33 GB ao mesmo tempo.
6. No fim aparece uma janela de conversa: escreve na caixa e carrega em **Enviar**. As respostas aparecem formatadas. Também podes usar `chat("A tua pergunta")` numa célula nova.
7. No fim: **Stop Session**, para não gastar a quota semanal de GPU.

Nos dois modelos, a tabela engram (11,5 GB) fica na RAM e o resto (cerca de 22 GB) vai para as duas T4 (2x 16 GB). Se não couber tudo, o llama.cpp põe o que sobra no CPU, e fica mais lento. Cada sessão nova volta a descarregar o modelo; sem Persistence `Files only`, também volta a compilar.

O notebook usa uma versão fixa do llama.cpp (a incluída no llama-cpp-python 0.3.38, verificada por SHA256), para que uma alteração no llama.cpp não parta a compilação.

Testado aqui em CPU com o Fable (2026-12-26), com o notebook inteiro: verificação SHA256 dos 2 ficheiros, arranque com a tabela engram, conversa em português e uma função Python com testes, a cerca de 5 a 6 tokens/s.

Testado aqui em CPU (2026-12-18), com as mesmas células: download e verificação SHA256, ajuste do pre-tokenizer, compilação do llama.cpp, arranque, conversa com histórico e os níveis de raciocínio off, low e high. No Kaggle (2026-12-20) o notebook detetou as 2 T4 e o CUDA 13, e a primeira compilação falhou com `CUDA::cuda_driver ... target was not found`. Está corrigido. Testado aqui depois disso (2026-12-20), sem GPU: a compilação com CUDA 13.0 para as T4 (sm_75) termina em 10 min com 4 CPUs, o binário arranca e é reutilizado na sessão seguinte, e a janela de conversa e o `chat()` mostram bem acentos, €, negrito e erros (contra um servidor simulado). A conversa nas T4 do Kaggle ainda não foi confirmada.

## Problemas conhecidos

- Log do endpoint com `unknown pre-tokenizer type: 'qwen4'`: a imagem do llama.cpp é anterior ao suporte do Qwen4 (início de dezembro de 2026). Apaga o endpoint e volta a criar com `LLAMA_IMAGE` numa versão mais recente.
- `missing permissions: inference.endpoints.read` (ou outro erro de permissões) no `deploy`: o token não tem acesso a Inference Endpoints. Em https://huggingface.co/settings/tokens usa um token **Fine-grained** com "Make calls to your Inference Endpoints" e "Manage your Inference Endpoints", e faz `hf auth login --token O_TEU_TOKEN`.
- `Payment method required`: a conta não tem cartão. Adiciona um em https://huggingface.co/settings/billing e repete o `deploy`. Nada é criado nem cobrado antes disso.
- `type='protected' is no longer supported`: tens uma versão antiga deste kit. Atualiza o repo (`git pull`).
- Para gerir um endpoint de uma organização, ou sem `hf auth login`, define `HF_NAMESPACE` com o nome da conta.

## Limitações

- Fable: é um fine-tune de terceiros (`banyohavlusu23`) com 400 exemplos atribuídos ao Fable 5. As alegações de qualidade são do autor e ninguém as verificou de forma independente.
- OBLITERATED: o GGUF é marcado pelo próprio autor como "research preview": só texto, contexto longo não qualificado.
- Um modelo de 35B não iguala o Claude em tarefas longas de programação. Espera mais erros em edições grandes.
- O OBLITERATED não tem salvaguardas: o que gerar é responsabilidade de quem o usa.
