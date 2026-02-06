# Scaling laws -- what changed between Kaplan and Chinchilla

| | Kaplan et al. 2020 | Hoffmann et al. 2022 |
|---|---|---|
| Recommendation | grow params faster than data | grow params and tokens equally |
| Tokens / param | well below 20 | ~20 |
| Reason for difference | fixed LR schedule across runs, smaller models | schedule matched to run length, larger sweep |

## Practical rules of thumb

- Compute C ~ 6 * N * D FLOPs for training.
- If inference volume is large, train a smaller model for longer than compute-optimal (LLaMA).
- Loss curves are predictable enough to forecast large runs from small ones.

Related notes: [kaplan2020scaling](../papers/kaplan2020scaling.md), [hoffmann2022training](../papers/hoffmann2022training.md),
[touvron2023llama](../papers/touvron2023llama.md)
