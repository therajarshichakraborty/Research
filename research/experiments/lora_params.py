"""Trainable parameters: full fine-tuning vs LoRA (Hu et al., 2022)."""

MODELS = {  # name: (layers, d_model)
    "BERT-base": (12, 768),
    "LLaMA-7B": (32, 4096),
    "GPT-3 175B": (96, 12288),
}


def full_attention_params(layers, d):
    return layers * 4 * d * d  # W_q, W_k, W_v, W_o


def lora_params(layers, d, rank, matrices=2):
    return layers * matrices * rank * (d + d)  # B (d x r) + A (r x d) per adapted matrix


if __name__ == "__main__":
    for name, (layers, d) in MODELS.items():
        full = full_attention_params(layers, d)
        print(f"{name}: attention weights {full / 1e6:,.0f}M")
        for r in (1, 4, 8, 64):
            lp = lora_params(layers, d, r)
            print(f"   r={r:<3} LoRA on W_q, W_v: {lp / 1e6:8.2f}M  ({100 * lp / full:.3f}% of attention)")
