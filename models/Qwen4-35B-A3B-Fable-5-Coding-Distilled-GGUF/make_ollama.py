"""Pair a quant from this repo with an engram (PLE) table so Ollama can import it.

    python make_ollama.py QUANT.gguf TABLE.gguf OUT_DIR

Ollama has no --ple option. It does import split GGUFs, so this writes the quant as file 1 of 2 and the
table as file 2 of 2, plus a Modelfile. Only header metadata changes; tensor data is copied as is.
The input files are not modified. Plain Python, no dependencies.
"""
import os
import shutil
import struct
import sys

TABLE = "per_layer_token_embd.weight"
# Same settings as Ollama's own qwen4:35b-a3b
MODELFILE = """FROM ./model-*.gguf
RENDERER qwen4
PARSER qwen4
REQUIRES 0.40.21
PARAMETER temperature 1
PARAMETER top_k 20
PARAMETER top_p 0.95
PARAMETER min_p 0
PARAMETER repeat_penalty 1
PARAMETER presence_penalty 0
"""
SIZE = {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1, 10: 8, 11: 8, 12: 8}


def u32(f):
    return struct.unpack("<I", f.read(4))[0]


def u64(f):
    return struct.unpack("<Q", f.read(8))[0]


def skip_value(f, t):
    if t == 8:
        f.seek(u64(f), 1)
    elif t == 9:
        et, n = u32(f), u64(f)
        if et in SIZE:
            f.seek(SIZE[et] * n, 1)
        else:
            for _ in range(n):
                skip_value(f, et)
    else:
        f.seek(SIZE[t], 1)


def read_header(path):
    """-> raw key/values without split.*, raw tensor infos, tensor names, alignment, data offset"""
    with open(path, "rb") as f:
        if f.read(4) != b"GGUF" or u32(f) != 3:
            sys.exit(f"{path}: not a GGUF v3 file")
        n_tensors, n_kv = u64(f), u64(f)
        kvs, names, align = [], [], 32
        for _ in range(n_kv):
            start = f.tell()
            key = f.read(u64(f)).decode()
            t = u32(f)
            at = f.tell()
            skip_value(f, t)
            end = f.tell()
            f.seek(start)
            raw = f.read(end - start)
            if key == "general.alignment":
                align = struct.unpack("<I", raw[at - start:])[0]
            if not key.startswith("split."):
                kvs.append(raw)
        start = f.tell()
        for _ in range(n_tensors):
            names.append(f.read(u64(f)).decode())
            f.seek(8 * u32(f) + 12, 1)
        end = f.tell()
        f.seek(start)
        infos = f.read(end - start)
        return kvs, infos, names, align, (end + align - 1) // align * align


def write_part(src, header, dst, index, total):
    kvs, infos, names, align, data = header
    kvs = kvs + [struct.pack("<Q", len(k)) + k + struct.pack("<I" + fmt, t, v) for k, t, fmt, v in (
        (b"split.no", 2, "H", index), (b"split.count", 2, "H", 2), (b"split.tensors.count", 5, "i", total))]
    head = b"GGUF" + struct.pack("<IQQ", 3, len(names), len(kvs)) + b"".join(kvs) + infos
    with open(src, "rb") as f, open(dst, "wb") as o:
        o.write(head + b"\0" * (-len(head) % align))
        f.seek(data)
        shutil.copyfileobj(f, o, 16 << 20)


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    quant, table, out = sys.argv[1:]
    q, t = read_header(quant), read_header(table)
    if TABLE in q[2]:
        sys.exit(f"{quant} already contains the engram table; import it directly.")
    if t[2] != [TABLE]:
        sys.exit(f"{table} is not an engram table (expected only {TABLE}).")
    os.makedirs(out, exist_ok=True)
    need = os.path.getsize(quant) + os.path.getsize(table)
    if shutil.disk_usage(out).free < need:
        sys.exit(f"Need {need / 1e9:.1f} GB free in {out}.")
    # Ollama rejects parts whose file types differ, so the table part keeps no model metadata of its own.
    t = ([kv for kv in t[0] if kv[8:].startswith(b"general.alignment")],) + t[1:]
    total = len(q[2]) + 1
    for i, (src, header) in enumerate(((quant, q), (table, t))):
        dst = os.path.join(out, f"model-{i + 1:05d}-of-00002.gguf")
        if os.path.exists(dst):
            sys.exit(f"{dst} already exists.")
        print("writing", dst, flush=True)
        write_part(src, header, dst, i, total)
    with open(os.path.join(out, "Modelfile"), "w") as f:
        f.write(MODELFILE)
    print(f"Done. Next:\n  cd {out}\n  ollama create qwen4-fable -f Modelfile\n  ollama run qwen4-fable")


if __name__ == "__main__":
    main()
