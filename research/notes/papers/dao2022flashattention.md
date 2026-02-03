# FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness

- **Authors:** Dao, Tri, Fu, Daniel Y., Ermon, Stefano, Rudra, Atri, et al.
- **Year:** 2022
- **Venue:** NeurIPS
- **Key:** `dao2022flashattention`
- **Tags:** transformers, efficiency, attention

## Summary

Computes exact attention in tiles that fit in on-chip SRAM, avoiding materialising the n x n matrix in HBM.

## Key ideas

- The bottleneck is memory traffic, not FLOPs.
- Online softmax lets each tile be normalised incrementally.
- Backward pass recomputes attention instead of storing it: more FLOPs, less memory, faster overall.

## Questions / follow-ups

- Good example of systems thinking unlocking longer contexts.
