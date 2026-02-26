# Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer

- **Authors:** Shazeer, Noam, Mirhoseini, Azalia, Maziarz, Krzysztof, Davis, Andy, et al.
- **Year:** 2017
- **Venue:** ICLR
- **Key:** `shazeer2017outrageously`
- **Tags:** scaling, efficiency

## Summary

A trainable gating network picks a few experts out of thousands per example, giving >1000x capacity with modest compute.

## Key ideas

- Noisy top-k gating keeps routing sparse and differentiable enough to train.
- Importance and load losses balance expert usage.
- Applied between LSTM layers for language modelling and translation.

## Questions / follow-ups

- Switch Transformer simplifies this to top-1.
