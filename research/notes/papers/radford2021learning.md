# Learning Transferable Visual Models From Natural Language Supervision

- **Authors:** Radford, Alec, Kim, Jong Wook, Hallacy, Chris, Ramesh, Aditya, et al.
- **Year:** 2021
- **Venue:** ICML
- **Key:** `radford2021learning`
- **Tags:** vision, multimodal

## Summary

CLIP trains image and text encoders contrastively on 400M image-caption pairs, enabling zero-shot classification from text prompts.

## Key ideas

- Symmetric InfoNCE loss over a batch of image-text pairs.
- Prompt templates such as 'a photo of a {label}' noticeably improve zero-shot accuracy.
- Much more robust to distribution shift than ImageNet-trained models.

## Questions / follow-ups

- CLIP text encoders are used to condition text-to-image diffusion models.

## Revisited -- after A Simple Framework for Contrastive Learning...

- CLIP's objective is SimCLR-style InfoNCE applied across modalities; both rely on large batches for many negatives.
