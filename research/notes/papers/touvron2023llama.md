# LLaMA: Open and Efficient Foundation Language Models

- **Authors:** Touvron, Hugo, Lavril, Thibaut, Izacard, Gautier, Martinet, Xavier, et al.
- **Year:** 2023
- **Venue:** arXiv preprint arXiv:2302.13971
- **Key:** `touvron2023llama`
- **Tags:** llm, scaling

## Summary

Foundation models from 7B to 65B trained only on public data; LLaMA-13B outperforms GPT-3 on most benchmarks.

## Key ideas

- Trains smaller models on far more tokens than Chinchilla-optimal because inference cost dominates.
- Architecture: pre-normalisation with RMSNorm, SwiGLU activations, rotary embeddings.
- Efficient implementation (memory-efficient attention, activation checkpointing).

## Questions / follow-ups

- Ties together RoPE, RMSNorm and the Chinchilla discussion.
