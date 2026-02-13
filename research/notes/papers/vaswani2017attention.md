# Attention Is All You Need

- **Authors:** Vaswani, Ashish, Shazeer, Noam, Parmar, Niki, Uszkoreit, Jakob, et al.
- **Year:** 2017
- **Venue:** NeurIPS
- **Key:** `vaswani2017attention`
- **Tags:** nlp, transformers, attention

## Summary

Drops recurrence entirely: an encoder-decoder built only from multi-head self-attention and feed-forward layers, faster to train and better on WMT'14.

## Key ideas

- Scaled dot-product attention divides by sqrt(d_k) so softmax does not saturate for large d_k.
- Multi-head attention lets the model attend to different representation subspaces in parallel.
- Constant path length between any two positions vs O(n) for RNNs; cost is O(n^2) in sequence length.
- Sinusoidal positional encodings inject order information without learned parameters.

## Questions / follow-ups

- Quadratic memory -> FlashAttention; positional encodings -> RoPE.

## Revisited -- after Neural Machine Translation of Rare Words...

- The transformer used a shared ~37k BPE vocabulary for En-De; subword units are part of why it handles rare words well.
