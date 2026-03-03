# Denoising Diffusion Implicit Models

- **Authors:** Song, Jiaming, Meng, Chenlin, Ermon, Stefano
- **Year:** 2021
- **Venue:** ICLR
- **Key:** `song2021denoising`
- **Tags:** generative, diffusion

## Summary

Defines non-Markovian forward processes with the same training objective as DDPM, enabling much faster and deterministic sampling.

## Key ideas

- No retraining: a DDPM-trained model can be sampled with DDIM.
- 10-50 steps give quality close to 1000-step DDPM.
- Deterministic sampling gives a meaningful latent space for interpolation.

## Questions / follow-ups

- Sampling speed is the main practical cost of diffusion.
