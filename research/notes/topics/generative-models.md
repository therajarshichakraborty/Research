# Generative models -- GANs vs VAEs vs diffusion

| | GAN | VAE | Diffusion |
|---|---|---|---|
| Training signal | adversarial game | ELBO (reconstruction + KL) | denoising / noise prediction |
| Likelihood | none | lower bound | lower bound |
| Training stability | fragile (mode collapse) | stable | stable |
| Sample quality | sharp | often blurry | sharp, diverse |
| Sampling cost | 1 forward pass | 1 forward pass | many steps (DDIM: 10-50) |

## Takeaways

- Diffusion won on quality and stability; its weakness is sampling speed.
- Latent diffusion combines the two: a VAE-style autoencoder for compression, diffusion for generation.
- The reparameterisation trick (VAE) and noise prediction (DDPM) are both ways of making sampling differentiable.

Related notes: [goodfellow2014generative](../papers/goodfellow2014generative.md), [kingma2014auto](../papers/kingma2014auto.md),
[ho2020denoising](../papers/ho2020denoising.md), [song2021denoising](../papers/song2021denoising.md), [rombach2022high](../papers/rombach2022high.md)
