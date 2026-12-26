#!/usr/bin/env bash
# Abre o Claude Code ligado ao endpoint do Qwen4-35B-A3B (criado com endpoint.py).
# Uso: /caminho/para/claude-qwen.sh [argumentos do claude]
# As variaveis valem so para este processo; o comando `claude` normal nao muda.
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"

URL="${ENDPOINT_URL:-$(cat "$DIR/endpoint.url" 2>/dev/null || true)}"
[[ -n "$URL" ]] || { echo "Sem URL. Corre primeiro: python3 $DIR/endpoint.py deploy" >&2; exit 1; }

# `hf auth token` renova tokens OAuth (login pelo browser) antes de os devolver.
TOKEN="${HF_TOKEN:-$(hf auth token 2>/dev/null | head -n1 || true)}"
[[ -n "$TOKEN" ]] || TOKEN="$(cat "${HF_HOME:-$HOME/.cache/huggingface}/token" 2>/dev/null || true)"
[[ -n "$TOKEN" ]] || { echo "Sem token HF. Corre: hf auth login" >&2; exit 1; }

export ANTHROPIC_BASE_URL="${URL%/}"
export ANTHROPIC_AUTH_TOKEN="$TOKEN"
unset ANTHROPIC_API_KEY
export ANTHROPIC_MODEL=qwen4
export ANTHROPIC_DEFAULT_OPUS_MODEL=qwen4
export ANTHROPIC_DEFAULT_SONNET_MODEL=qwen4
export ANTHROPIC_DEFAULT_HAIKU_MODEL=qwen4
# O Claude Code nao conhece o modelo "qwen4" e assumiria 1M de contexto; o servidor tem 262 144.
export CLAUDE_CODE_MAX_CONTEXT_TOKENS="${CLAUDE_CODE_MAX_CONTEXT_TOKENS:-262144}"
# Se o endpoint estiver desligado (scale-to-zero), espera ate 10 min que arranque.
export ANTHROPIC_CUSTOM_HEADERS="X-Scale-Up-Timeout: 600"
export API_TIMEOUT_MS="${API_TIMEOUT_MS:-900000}"
export CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1

exec claude "$@"
