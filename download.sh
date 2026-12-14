#!/usr/bin/env bash
# Descarrega os pesos de um ou mais modelos OBLITERATUS a partir do Hugging Face,
# fixados na revisao registada em MANIFEST.json.
#
# Uso:
#   ./download.sh list
#   ./download.sh <nome-do-modelo> [destino] [-- opcoes extra do hf download]
#   ./download.sh all [destino]
#
# Exemplos:
#   ./download.sh Qwen3-4B-OBLITERATED ~/modelos
#   ./download.sh Qwen4-35B-A3B-OBLITERATED-GGUF ~/modelos -- --include "*Q4_K_M*"
#
# Requer: python3 e huggingface_hub (pip install -U huggingface_hub).
set -euo pipefail
cd "$(dirname "$0")"

manifest() { python3 -c "import json,sys;[print(m['name'],m['repo'],m['revision'],m['total_bytes']) for m in json.load(open('MANIFEST.json'))['models']]"; }

target="${1:-list}"; shift || true
dest="."; if [[ $# -gt 0 && "$1" != "--" ]]; then dest="$1"; shift; fi
[[ "${1:-}" == "--" ]] && shift
extra=("$@")

if [[ "$target" == "list" ]]; then
  manifest | awk '{printf "%-60s %10.1f GB\n", $1, $4/1e9}'; exit 0
fi

if command -v hf >/dev/null 2>&1; then HF=(hf download)
elif command -v huggingface-cli >/dev/null 2>&1; then HF=(huggingface-cli download)
else echo "Instala o CLI: pip install -U huggingface_hub" >&2; exit 1; fi

found=0
while read -r name repo rev _; do
  if [[ "$target" == "all" || "$target" == "$name" ]]; then
    found=1
    echo ">> $repo @ $rev -> $dest/$name"
    "${HF[@]}" "$repo" --revision "$rev" --local-dir "$dest/$name" "${extra[@]}"
  fi
done < <(manifest)

[[ $found -eq 1 ]] || { echo "Modelo desconhecido: $target (usa ./download.sh list)" >&2; exit 1; }
