# Normalisation layers -- comparison

| | Batch Norm | Layer Norm | RMSNorm |
|---|---|---|---|
| Statistics over | batch (per feature) | features (per example) | features, no mean |
| Train/test behaviour | differs (running stats) | identical | identical |
| Small batches | unstable | fine | fine |
| Typical use | CNNs | Transformers, RNNs | Modern LLMs (LLaMA) |

## Takeaways

- BN's benefit is better explained by a smoother optimisation landscape than by "internal covariate shift".
- For sequence models, per-example normalisation (LN) is the safe default.
- Pre-LN transformers train more stably than post-LN without warm-up tricks.

Related notes: [ioffe2015batch](../papers/ioffe2015batch.md), [ba2016layer](../papers/ba2016layer.md)
