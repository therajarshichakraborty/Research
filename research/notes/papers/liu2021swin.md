# Swin Transformer: Hierarchical Vision Transformer using Shifted Windows

- **Authors:** Liu, Ze, Lin, Yutong, Cao, Yue, Hu, Han, et al.
- **Year:** 2021
- **Venue:** ICCV
- **Key:** `liu2021swin`
- **Tags:** vision, transformers

## Summary

A hierarchical vision transformer that computes self-attention in local windows and shifts them between layers to connect neighbouring windows.

## Key ideas

- Cost is linear in image size instead of quadratic.
- Patch merging builds a CNN-like feature pyramid usable for detection and segmentation.
- Strong results on COCO and ADE20K, not just classification.

## Questions / follow-ups

- Inductive biases are coming back into transformers.
