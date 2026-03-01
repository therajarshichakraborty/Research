# A Simple Framework for Contrastive Learning of Visual Representations

- **Authors:** Chen, Ting, Kornblith, Simon, Norouzi, Mohammad, Hinton, Geoffrey
- **Year:** 2020
- **Venue:** ICML
- **Key:** `chen2020simple`
- **Tags:** vision, self-supervised

## Summary

SimCLR: learn representations by pulling together two augmented views of the same image and pushing apart other images in the batch.

## Key ideas

- Composition of augmentations (crop + colour distortion) is crucial.
- A non-linear projection head before the loss improves the learned representation.
- Benefits from large batches and long training.

## Questions / follow-ups

- Same InfoNCE loss as CLIP, but within one modality.
