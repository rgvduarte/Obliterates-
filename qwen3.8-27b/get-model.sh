#!/usr/bin/env bash
# Descarrega e verifica (SHA256) um ficheiro GGUF do Qwen3.8-27B-OBLITERATED,
# fixado na revisao abaixo. Imprime o caminho do ficheiro no stdout.
#
# Uso: ./get-model.sh [QUANT]
#   QUANT: auto (default) | Q2_K | Q3_K_M | IQ4_XS | Q4_K_M | Q5_K_M | Q6_K | Q8_0 | mmproj
set -euo pipefail
cd "$(dirname "$0")"

REPO=OBLITERATUS/Qwen3.8-27B-OBLITERATED
REV=a58c3b53b3ce71551eafde2ed5ec8df48e0f4ff8
DIR=models

log() { echo "$@" >&2; }

sha_for() {
  case "$1" in
    Q2_K)   echo 55f4575438582ed20920730ccf89bec8db5aa03184d99fa2072a74a867996e03 ;;
    Q3_K_M) echo 2d088b821df3660904dd0006afd126ed9828a5d4fbd4beac43f6bde9a1b33f23 ;;
    IQ4_XS) echo f269deda48b0b703488bed23d7b3152f8003d7bfc14e6a327bd8757a5baac331 ;;
    Q4_K_M) echo 1f74330b211a8253c96f1bf586cba6eb56d37117c97ed9e6eec18c198a4e7fe5 ;;
    Q5_K_M) echo 87a69c85238854607fb58876347471f37db939d121ffc9c3dd18706186fd65f9 ;;
    Q6_K)   echo 3535d4a15b75840fb391138ce04e6c73fde709320c6f5fe788cdbd586ee08e3a ;;
    Q8_0)   echo afa839b2fa5bc890e5735031dda2c6239d3b6bba3b6ffa29477cbc14a2e1f221 ;;
    mmproj) echo e484e3b7e907ed0e0644c0de56c3f5929c7ad5c9c6cc84d35a9d8dc08d461545 ;;
    *) return 1 ;;
  esac
}

file_for() {
  if [[ "$1" == mmproj ]]; then echo mmproj-model-bf16.gguf
  else echo "Qwen3.8-27B-OBLITERATED-$1.gguf"; fi
}

# Memoria disponivel para o modelo, em GB: VRAM NVIDIA, ou ~70% da RAM num Mac
# (memoria unificada), ou ~80% da RAM em CPU.
mem_gb() {
  if command -v nvidia-smi >/dev/null 2>&1; then
    nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | awk '{s+=$1} END {printf "%d", s/1024}'
  elif [[ "$(uname)" == Darwin ]]; then
    echo $(( $(sysctl -n hw.memsize) / 1073741824 * 70 / 100 ))
  elif [[ -r /proc/meminfo ]]; then
    awk '/MemTotal/ {printf "%d", $2/1048576*0.8}' /proc/meminfo
  else
    echo 20
  fi
}

# Tamanho do ficheiro + ~3 GB para contexto de 32k.
auto_quant() {
  local m; m=$(mem_gb)
  log "Memoria util detetada: ~${m} GB"
  if   (( m >= 33 )); then echo Q8_0
  elif (( m >= 26 )); then echo Q6_K
  elif (( m >= 23 )); then echo Q5_K_M
  elif (( m >= 20 )); then echo Q4_K_M
  elif (( m >= 19 )); then echo IQ4_XS
  elif (( m >= 17 )); then echo Q3_K_M
  else
    (( m >= 14 )) || log "AVISO: menos de 14 GB; o modelo vai correr muito devagar ou nao arrancar."
    echo Q2_K
  fi
}

sha256() {
  if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1" | cut -d' ' -f1
  else shasum -a 256 "$1" | cut -d' ' -f1; fi
}

QUANT="${1:-auto}"
[[ "$QUANT" == auto ]] && QUANT=$(auto_quant)
SHA=$(sha_for "$QUANT") || { log "Quant desconhecido: $QUANT"; exit 1; }
FILE=$(file_for "$QUANT")
mkdir -p "$DIR"

if [[ -f "$DIR/$FILE" && -f "$DIR/$FILE.ok" ]]; then
  echo "$DIR/$FILE"; exit 0
fi

if [[ ! -f "$DIR/$FILE" ]]; then
  log "A descarregar $FILE ($QUANT) ..."
  if command -v hf >/dev/null 2>&1; then
    hf download "$REPO" "$FILE" --revision "$REV" --local-dir "$DIR" >&2
  else
    curl -fL -C - --retry 5 -o "$DIR/$FILE.part" \
      "https://huggingface.co/$REPO/resolve/$REV/$FILE" >&2
    mv "$DIR/$FILE.part" "$DIR/$FILE"
  fi
fi

log "A verificar SHA256 ..."
GOT=$(sha256 "$DIR/$FILE")
if [[ "$GOT" != "$SHA" ]]; then
  log "SHA256 nao confere ($GOT). Apaga $DIR/$FILE e tenta de novo."
  exit 1
fi
touch "$DIR/$FILE.ok"
echo "$DIR/$FILE"
