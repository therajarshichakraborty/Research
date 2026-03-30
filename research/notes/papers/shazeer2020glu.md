# GLU Variants Improve Transformer

- **Authors:** Shazeer, Noam
- **Year:** 2020
- **Venue:** arXiv preprint arXiv:2002.05202
- **Key:** `shazeer2020glu`
- **Tags:** transformers, architecture

## Summary

Replaces the transformer's ReLU feed-forward layer with gated linear unit variants such as SwiGLU and GEGLU, improving perplexity.

## Key ideas

- FFN(x) = (Swish(xW) * xV) W2: an elementwise gate on a second projection.
- Hidden size reduced by 2/3 to keep parameters and compute constant.
- Famous for its conclusion attributing success to 'divine benevolence'.

## Questions / follow-ups

- SwiGLU is now standard in LLaMA-style models.
