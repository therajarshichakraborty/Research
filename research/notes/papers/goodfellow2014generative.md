# Generative Adversarial Nets

- **Authors:** Goodfellow, Ian, Pouget-Abadie, Jean, Mirza, Mehdi, Xu, Bing, et al.
- **Year:** 2014
- **Venue:** NeurIPS
- **Key:** `goodfellow2014generative`
- **Tags:** generative

## Summary

A generator and a discriminator play a minimax game; at the optimum the generator matches the data distribution.

## Key ideas

- With an optimal discriminator the objective reduces to Jensen-Shannon divergence.
- The non-saturating generator loss gives stronger gradients early in training.
- No explicit likelihood; training instability and mode collapse are the main costs.

## Questions / follow-ups

- Contrast with VAEs (explicit ELBO) and diffusion (stable training).
