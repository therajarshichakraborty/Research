# SGDR: Stochastic Gradient Descent with Warm Restarts

- **Authors:** Loshchilov, Ilya, Hutter, Frank
- **Year:** 2017
- **Venue:** ICLR
- **Key:** `loshchilov2017sgdr`
- **Tags:** optimization

## Summary

Cosine-annealed learning rate with periodic warm restarts gives faster convergence and good anytime performance.

## Key ideas

- Each cycle decays the learning rate along a half cosine.
- Cycle length can grow geometrically (T_mult).
- Snapshots at the end of cycles form a cheap ensemble.

## Questions / follow-ups

- The cosine part (without restarts) is now the default LLM schedule.
