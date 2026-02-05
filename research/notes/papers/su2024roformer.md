# RoFormer: Enhanced Transformer with Rotary Position Embedding

- **Authors:** Su, Jianlin, Lu, Yu, Pan, Shengfeng, Murtadha, Ahmed, et al.
- **Year:** 2024
- **Venue:** Neurocomputing
- **Key:** `su2024roformer`
- **Tags:** transformers, attention

## Summary

Encodes position by rotating query and key vectors, so their dot product depends only on relative position.

## Key ideas

- Rotation is applied pairwise to dimensions with geometrically spaced frequencies.
- Relative-position behaviour with absolute-position implementation cost.
- Long-range decay of attention as relative distance grows.

## Questions / follow-ups

- RoPE scaling / interpolation tricks for context extension.
