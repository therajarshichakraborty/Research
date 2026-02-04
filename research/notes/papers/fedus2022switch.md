# Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity

- **Authors:** Fedus, William, Zoph, Barret, Shazeer, Noam
- **Year:** 2022
- **Venue:** Journal of Machine Learning Research
- **Key:** `fedus2022switch`
- **Tags:** transformers, scaling, efficiency

## Summary

A mixture-of-experts transformer that routes each token to a single expert (top-1), decoupling parameter count from per-token compute.

## Key ideas

- Auxiliary load-balancing loss keeps experts evenly used.
- Capacity factor caps tokens per expert; overflow tokens skip the layer.
- Selective bfloat16 precision and smaller init improve stability.

## Questions / follow-ups

- How do MoE scaling laws compare with dense ones?
