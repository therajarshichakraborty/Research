# An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale

- **Authors:** Dosovitskiy, Alexey, Beyer, Lucas, Kolesnikov, Alexander, Weissenborn, Dirk, et al.
- **Year:** 2021
- **Venue:** ICLR
- **Key:** `dosovitskiy2021image`
- **Tags:** vision, transformers

## Summary

ViT splits an image into 16x16 patches, embeds them linearly and feeds them to a plain transformer encoder.

## Key ideas

- With less inductive bias than CNNs, ViT needs large pre-training (ImageNet-21k / JFT-300M) to win.
- Learned 1-D position embeddings recover 2-D structure on their own.
- Attention distance grows with depth; some heads attend globally even in early layers.

## Questions / follow-ups

- DeiT shows how to train ViTs data-efficiently with distillation.

## Revisited -- after Swin Transformer

- Swin re-introduces locality and hierarchy (shifted windows, patch merging) and gets linear cost in image size.

## Revisited -- after Masked Autoencoders Are Scalable Vision Learners

- MAE removes ViT's dependence on huge labelled datasets: mask 75% of patches, reconstruct pixels, and the encoder only sees visible patches.
