# Adam: A Method for Stochastic Optimization

- **Authors:** Kingma, Diederik P., Ba, Jimmy
- **Year:** 2015
- **Venue:** ICLR
- **Key:** `kingma2015adam`
- **Tags:** optimization

## Summary

Adaptive per-parameter learning rates from running estimates of the first and second moments of the gradient, with bias correction.

## Key ideas

- Bias correction matters early in training when the moment estimates are initialised at zero.
- Defaults beta1=0.9, beta2=0.999, eps=1e-8 work surprisingly often.
- Update magnitude is roughly bounded by the step size, making it scale-invariant to gradients.

## Questions / follow-ups

- Read AdamW (decoupled weight decay) -- L2 in Adam is not the same as weight decay.

## Revisited -- after Decoupled Weight Decay Regularization

- With Adam, L2 regularisation is not weight decay: the L2 gradient is rescaled by 1/sqrt(v). Use AdamW.
