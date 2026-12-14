#!/usr/bin/env bash
# Arranca o servidor local llama.cpp: interface de chat e API compativel com
# OpenAI em http://localhost:8080 (API em /v1).
#
# Uso: ./start.sh [QUANT]
# Variaveis opcionais:
#   PORT=8080  HOST=127.0.0.1  CTX=32768
#   THINKING=1     liga o modo de raciocinio por defeito
#   VISION=1       ativa entrada de imagens (descarrega mmproj, +0,9 GB)
#   API_KEY=...    exige esta chave nos pedidos (usa sempre se HOST nao for local)
#   LLAMA_SERVER=/caminho/para/llama-server
set -euo pipefail
cd "$(dirname "$0")"

QUANT="${1:-${QUANT:-auto}}"
PORT="${PORT:-8080}"
HOST="${HOST:-127.0.0.1}"
CTX="${CTX:-32768}"
BIN="${LLAMA_SERVER:-$(command -v llama-server || true)}"

if [[ -z "$BIN" ]]; then
  echo "llama-server nao encontrado." >&2
  echo "  Mac:            brew install llama.cpp" >&2
  echo "  Linux/Windows:  https://github.com/ggml-org/llama.cpp/releases" >&2
  exit 1
fi

MODEL=$(./get-model.sh "$QUANT")

# Settings recomendados no model card: greedy + repetition penalty 1.15.
args=(-m "$MODEL" --jinja -c "$CTX" -ngl 999 --host "$HOST" --port "$PORT"
      --temp 0 --repeat-penalty 1.15 -n 4096)
[[ "${VISION:-0}" == 1 ]] && args+=(--mmproj "$(./get-model.sh mmproj)")
# O llama-server liga o thinking por defeito; o model card recomenda desligado.
if [[ "${THINKING:-0}" == 1 ]]; then args+=(--reasoning on); else args+=(--reasoning off); fi
[[ -n "${API_KEY:-}" ]] && args+=(--api-key "$API_KEY")

echo "Modelo: $MODEL" >&2
echo "Abre http://localhost:$PORT  (API: http://localhost:$PORT/v1)" >&2
exec "$BIN" "${args[@]}"
