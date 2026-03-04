# High-Resolution Image Synthesis with Latent Diffusion Models

- **Authors:** Rombach, Robin, Blattmann, Andreas, Lorenz, Dominik, Esser, Patrick, et al.
- **Year:** 2022
- **Venue:** CVPR
- **Key:** `rombach2022high`
- **Tags:** generative, diffusion, multimodal

## Summary

Runs diffusion in the latent space of a pre-trained autoencoder, drastically cutting compute; the basis of Stable Diffusion.

## Key ideas

- The autoencoder removes imperceptible detail so diffusion focuses on semantics.
- Cross-attention layers condition the U-Net on text or other modalities.
- Mild compression (downsampling factor 4-8) gives the best quality/compute trade-off.

## Questions / follow-ups

- Write a topic note comparing GANs, VAEs and diffusion.
