# Decoupled Weight Decay Regularization

- **Authors:** Loshchilov, Ilya, Hutter, Frank
- **Year:** 2019
- **Venue:** ICLR
- **Key:** `loshchilov2019decoupled`
- **Tags:** optimization, regularization

## Summary

Shows L2 regularisation and weight decay are not equivalent for adaptive optimisers and proposes AdamW, which applies decay directly to the weights.

## Key ideas

- In Adam, the L2 gradient gets divided by sqrt(v), so heavily-updated weights are decayed less.
- Decoupling makes the optimal learning rate and decay factor more independent.
- Closes much of the generalisation gap between Adam and SGD with momentum.

## Questions / follow-ups

- AdamW is the default optimiser for transformers.
