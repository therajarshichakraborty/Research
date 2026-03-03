# Denoising Diffusion Probabilistic Models

- **Authors:** Ho, Jonathan, Jain, Ajay, Abbeel, Pieter
- **Year:** 2020
- **Venue:** NeurIPS
- **Key:** `ho2020denoising`
- **Tags:** generative, diffusion

## Summary

Learns to reverse a fixed Gaussian noising process; a simplified noise-prediction objective gives high-quality image samples.

## Key ideas

- Forward process has a closed form: x_t can be sampled directly from x_0.
- Predicting the noise eps with an MSE loss works better than predicting the mean.
- Connection to denoising score matching and Langevin dynamics.

## Questions / follow-ups

- Sampling needs ~1000 steps -> DDIM and distillation for speed.

## Revisited -- after Denoising Diffusion Implicit Models

- DDIM samples the same trained model in 10-50 deterministic steps instead of 1000 stochastic ones.
