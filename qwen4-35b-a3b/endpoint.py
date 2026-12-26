#!/usr/bin/env python3
"""Gere o Hugging Face Inference Endpoint do Qwen4-35B-A3B (Fable-5 Coding Distill ou OBLITERATED).

Uso:
  python3 endpoint.py deploy     cria o endpoint (pede confirmacao: custa dinheiro)
  python3 endpoint.py status     estado e URL
  python3 endpoint.py pause      para de cobrar (mantem a configuracao)
  python3 endpoint.py resume     volta a ligar
  python3 endpoint.py delete     apaga o endpoint

Modelo (variavel MODELO):
  fable        (por defeito) Qwen4-35B-A3B Fable-5 Coding Distill, o principal para programar
  obliterated  Qwen4-35B-A3B-OBLITERATED, sem filtros
  Ex.: MODELO=obliterated python3 endpoint.py deploy

Requer: pip install -U huggingface_hub  e  hf auth login (token com permissao de escrita).
"""
import os
import sys
from pathlib import Path

from huggingface_hub import HfApi

MODELO = os.environ.get("MODELO", "fable")
if MODELO not in {"fable", "obliterated"}:
    sys.exit("MODELO tem de ser fable ou obliterated.")
NAME = os.environ.get("ENDPOINT_NAME", f"qwen4-{MODELO}")
NAMESPACE = os.environ.get("HF_NAMESPACE") or None  # por defeito: o utilizador do login
IMAGE = os.environ.get("LLAMA_IMAGE", "ghcr.io/ggml-org/llama.cpp:server-cuda")
INSTANCE = os.environ.get("INSTANCE", "nvidia-l40s")  # 1x L40S 48 GB; alternativa: nvidia-a100
PRICE = {"nvidia-l40s": 1.8, "nvidia-a100": 2.5, "nvidia-h200": 5.0}
URL_FILE = Path(__file__).with_name("endpoint.url")

# llama-server le toda a configuracao de variaveis de ambiente.
ENV = {
    "LLAMA_ARG_HOST": "0.0.0.0",
    "LLAMA_ARG_PORT": "8080",
    "LLAMA_ARG_N_GPU_LAYERS": "999",
    "LLAMA_ARG_CTX_SIZE": "262144",  # Claude Code compacta perto dos 200k tokens
    "LLAMA_ARG_JINJA": "1",
    "LLAMA_ARG_ALIAS": "qwen4",
}

if MODELO == "fable":
    # O GGUF do Fable nao traz a tabela engram (per_layer_token_embd, 21,8 GB): vem de outro repositorio.
    # O endpoint monta o repositorio da tabela em /repository e o llama-server descarrega o modelo (22 GB) ao arrancar.
    REPO = "banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF"
    REVISION = "6bc7274c734dc24355b5a736b1f9c95510d74975"
    DOWNLOAD = "44 GB"
    ENV |= {
        "LLAMA_ARG_HF_REPO": "banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF",
        "LLAMA_ARG_HF_FILE": "Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF-Q4_K_M.gguf",
        "LLAMA_CACHE": "/tmp/llama.cpp",
        "LLAMA_ARG_SHARD": "/repository/Qwen4-35B-A3B-PLE-Q8_0.gguf",
        "LLAMA_ARG_OVERRIDE_TENSOR": "per_layer_token_embd=CPU",  # a tabela fica na RAM, nao na GPU
        # Amostragem do proprio GGUF (a do Qwen4).
        "LLAMA_ARG_TEMPERATURE": "1.0",
        "LLAMA_ARG_TOP_P": "0.95",
        "LLAMA_ARG_MIN_P": "0",
        "LLAMA_ARG_TOP_K": "20",
    }
else:
    REPO = "OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF"
    REVISION = "3a17b19e4d9a68de131b33bb14e1fda44ec41a34"
    DOWNLOAD = "33 GB"
    ENV |= {
        "LLAMA_ARG_MODEL": "/repository/Qwen4-35B-A3B-OBLITERATED-Q4_K_M-00001-of-00003.gguf",
        # Sampling recomendado no model card (modo thinking).
        "LLAMA_ARG_TEMPERATURE": "0.7",
        "LLAMA_ARG_TOP_P": "0.95",
        "LLAMA_ARG_MIN_P": "0.08",
        "LLAMA_ARG_TOP_K": "0",
    }


def save_url(ep):
    if ep.url:
        URL_FILE.write_text(ep.url + "\n")
        print(f"URL: {ep.url}  (guardado em {URL_FILE.name})")


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in {"deploy", "status", "pause", "resume", "delete"}:
        print(__doc__)
        sys.exit(1)
    cmd, api = sys.argv[1], HfApi()

    if cmd == "deploy":
        price = PRICE.get(INSTANCE, "?")
        print(f"Vai criar '{NAME}' em 1x {INSTANCE} (~{price} USD/hora enquanto ligado).")
        print("Desliga sozinho apos 15 min sem uso; o arranque seguinte demora alguns minutos.")
        if input("Continuar? [s/N] ").strip().lower() not in {"s", "sim", "y", "yes"}:
            sys.exit("Cancelado.")
        ep = api.create_inference_endpoint(
            NAME,
            repository=REPO,
            revision=REVISION,
            framework="custom",
            task="text-generation",
            accelerator="gpu",
            instance_type=INSTANCE,
            instance_size="x1",
            region="us",
            type="authenticated",
            namespace=NAMESPACE,
            min_replica=0,
            max_replica=1,
            scale_to_zero_timeout=15,
            custom_image={"url": IMAGE, "port": 8080, "healthRoute": "/health"},
            env=ENV,
        )
        print(f"A arrancar (descarrega {DOWNLOAD} e carrega na GPU; 10 a 20 min) ...")
        ep.wait(timeout=3600)
        save_url(ep)
        print("Pronto. Liga o Claude Code com: ./claude-qwen.sh")
        return

    ep = api.get_inference_endpoint(NAME, namespace=NAMESPACE)
    if cmd == "status":
        print(f"{ep.name}: {ep.status}")
        save_url(ep)
    elif cmd == "pause":
        ep.pause()
        print("Em pausa. Nao cobra ate fazeres resume.")
    elif cmd == "resume":
        ep.resume()
        print("A ligar ...")
        ep.wait(timeout=3600)
        save_url(ep)
    elif cmd == "delete":
        if input(f"Apagar '{NAME}' de vez? [s/N] ").strip().lower() in {"s", "sim", "y", "yes"}:
            ep.delete()
            URL_FILE.unlink(missing_ok=True)
            print("Apagado.")


if __name__ == "__main__":
    main()
