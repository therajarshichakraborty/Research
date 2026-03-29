# Root Mean Square Layer Normalization

- **Authors:** Zhang, Biao, Sennrich, Rico
- **Year:** 2019
- **Venue:** NeurIPS
- **Key:** `zhang2019root`
- **Tags:** normalization, efficiency

## Summary

Drops the mean-centring of LayerNorm and normalises only by the root mean square, keeping performance with less compute.

## Key ideas

- Re-scaling invariance, not re-centring, is what matters.
- 7-64% faster than LayerNorm depending on the model.
- Partial RMSNorm estimates the RMS from a subset of dimensions.

## Questions / follow-ups

- Used in LLaMA and most later open LLMs.
