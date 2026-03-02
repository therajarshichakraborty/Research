# Masked Autoencoders Are Scalable Vision Learners

- **Authors:** He, Kaiming, Chen, Xinlei, Xie, Saining, Li, Yanghao, et al.
- **Year:** 2022
- **Venue:** CVPR
- **Key:** `he2022masked`
- **Tags:** vision, self-supervised, transformers

## Summary

Masks 75% of image patches and trains a ViT encoder plus light decoder to reconstruct the missing pixels.

## Key ideas

- The encoder only processes visible patches, making pre-training ~3x faster.
- A high masking ratio is needed because images are spatially redundant.
- ViT-Huge reaches 87.8% on ImageNet-1k using only ImageNet-1k data.

## Questions / follow-ups

- BERT-style pre-training finally works for vision.
