# Efficiency -- where the time and memory go

| Bottleneck | Technique | Paper |
|---|---|---|
| Attention memory traffic | tiled, IO-aware kernels | FlashAttention |
| Quadratic attention cost | linear-time selective SSMs | Mamba |
| Dense compute per token | sparse mixture-of-experts | Shazeer 2017, Switch |
| Fine-tuning memory | low-rank adapters, 4-bit base | LoRA, QLoRA |
| KV-cache fragmentation | paged KV cache | vLLM |
| Normalisation overhead | RMSNorm | Zhang & Sennrich 2019 |

## Takeaways

- On modern GPUs, memory bandwidth and capacity are usually the limit, not FLOPs.
- Many wins come from systems work (kernels, memory layout) rather than new maths.
- See `experiments/kv_cache.py` and `experiments/online_softmax.py` for small demonstrations.
