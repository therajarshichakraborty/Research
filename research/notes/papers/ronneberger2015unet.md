# U-Net: Convolutional Networks for Biomedical Image Segmentation

- **Authors:** Ronneberger, Olaf, Fischer, Philipp, Brox, Thomas
- **Year:** 2015
- **Venue:** MICCAI
- **Key:** `ronneberger2015unet`
- **Tags:** vision, architecture

## Summary

A symmetric encoder-decoder with skip connections between matching resolutions, trained end-to-end from very few annotated images.

## Key ideas

- Skip connections carry high-resolution detail the decoder would otherwise lose.
- Heavy elastic-deformation augmentation compensates for tiny datasets.
- Weighted loss emphasises the borders between touching cells.

## Questions / follow-ups

- U-Net is the standard denoiser backbone in diffusion models (Ho et al., 2020).

## Revisited -- after High-Resolution Image Synthesis with Latent...

- Latent diffusion keeps the U-Net but runs it on autoencoder latents and adds cross-attention for text conditioning.
