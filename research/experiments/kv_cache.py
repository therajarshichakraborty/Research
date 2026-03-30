"""KV-cache memory for autoregressive decoding -- why serving is memory-bound (Kwon et al., 2023)."""

MODELS = {  # name: (layers, d_model, bytes per value)
    "LLaMA-7B (fp16)": (32, 4096, 2),
    "LLaMA-65B (fp16)": (80, 8192, 2),
    "GPT-3 175B (fp16)": (96, 12288, 2),
}


def kv_bytes_per_token(layers, d_model, dtype_bytes):
    return 2 * layers * d_model * dtype_bytes  # one key and one value vector per layer


if __name__ == "__main__":
    for name, cfg in MODELS.items():
        per_tok = kv_bytes_per_token(*cfg)
        print(f"{name:<18} {per_tok / 2**20:5.2f} MiB/token  "
              f"2k ctx: {2048 * per_tok / 2**30:5.2f} GiB  batch 32: {32 * 2048 * per_tok / 2**30:7.1f} GiB")
