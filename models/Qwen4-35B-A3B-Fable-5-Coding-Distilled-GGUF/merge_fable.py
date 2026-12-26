"""Build the Fable 5 BF16 checkpoint on CPU. Requires torch, safetensors, huggingface_hub.
Run python merge_fable.py [new-output-directory]. Allow ~150 GB across cache and output.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import torch
from huggingface_hub import hf_hub_download
from safetensors import safe_open
from safetensors.torch import save_file

BASE = "Qwen/Qwen4-35B-A3B"
REV = "c93e56b88723044caa5fb44d752795e41f7a0cc8"
SOURCE = "banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF"
ADAPTER_REV = "ddc45d5ce879ca947f31e9d2da2009d262bdd97a"
INDEX = "model.safetensors.index.json"


def prepare():
    index = Path(hf_hub_download(BASE, INDEX, revision=REV))
    weights = json.loads(index.read_bytes())["weight_map"]
    path = hf_hub_download(SOURCE, "adapter_bf16.safetensors", revision=ADAPTER_REV)
    with safe_open(path, framework="pt") as f:
        meta = f.metadata()
        if hashlib.sha256(index.read_bytes()).hexdigest() != meta["index_sha256"]:
            raise ValueError("Base index mismatch")
        scale = float(meta["alpha"]) / int(meta["rank"])
        updates = {}
        for key in f.keys():
            if key.endswith(".lora_A"):
                prefix = key.removesuffix(".lora_A")
                name = prefix.replace("model.layers.", "model.language_model.layers.") + ".weight"
                updates[name] = (f.get_tensor(key), f.get_tensor(prefix + ".lora_B"), scale)
        if len(updates) != 250 or len(f.keys()) != 500 or updates.keys() - weights.keys():
            raise ValueError("Unexpected adapter targets")
    return index, weights, updates


def merge_shard(src, dst, changes):
    if not changes:
        shutil.copyfile(src, dst)
        return
    with safe_open(src, framework="pt") as f:
        tensors = {k: f.get_tensor(k) for k in f.keys()}
        for name, (a, b, scale) in changes.items():
            w = tensors[name]
            if w.dtype != torch.bfloat16 or w.shape != (b.shape[0], a.shape[1]):
                raise ValueError(name)
            merged = torch.addmm(w.float(), b.float(), a.float(), alpha=scale).bfloat16()
            if not torch.isfinite(merged).all():
                raise ValueError(name)
            tensors[name] = merged
        save_file(tensors, dst, metadata=f.metadata())


def main(out):
    from huggingface_hub import list_repo_files
    index, weights, updates = prepare()
    out.mkdir(parents=True, exist_ok=False)
    for file in list_repo_files(BASE, revision=REV):
        if file != INDEX and not file.endswith(".safetensors") and file not in {"README.md", ".gitattributes"}:
            hf_hub_download(BASE, file, revision=REV, local_dir=out)
    for shard in sorted(set(weights.values())):
        changes = {k: v for k, v in updates.items() if weights[k] == shard}
        print(shard, len(changes), "updates", flush=True)
        if changes:
            merge_shard(hf_hub_download(BASE, shard, revision=REV), out / shard, changes)
        else:
            hf_hub_download(BASE, shard, revision=REV, local_dir=out)
    shutil.copyfile(index, out / INDEX)
    print("Merged 250 matrices into", out)


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "Fable-5-BF16"))

