# Auto-Encoding Variational Bayes

- **Authors:** Kingma, Diederik P., Welling, Max
- **Year:** 2014
- **Venue:** ICLR
- **Key:** `kingma2014auto`
- **Tags:** generative

## Summary

Trains a latent-variable model and an amortised inference network jointly by maximising the ELBO with the reparameterisation trick.

## Key ideas

- Reparameterisation z = mu + sigma * eps makes the sampling step differentiable.
- ELBO = reconstruction term - KL(q(z|x) || p(z)).
- Gaussian KL has a closed form, so only the reconstruction term needs Monte Carlo.

## Questions / follow-ups

- Why are VAE samples blurry? Gaussian decoder likelihood is one reason.
