# Proximal Policy Optimization Algorithms

- **Authors:** Schulman, John, Wolski, Filip, Dhariwal, Prafulla, Radford, Alec, et al.
- **Year:** 2017
- **Venue:** arXiv preprint arXiv:1707.06347
- **Key:** `schulman2017proximal`
- **Tags:** rl, optimization

## Summary

A policy-gradient method that clips the probability ratio between new and old policies, giving TRPO-like stability with first-order optimisation.

## Key ideas

- Clipped surrogate objective removes the incentive to move the policy too far in one update.
- Several epochs of minibatch updates per batch of samples.
- Simple to implement and robust across Atari and MuJoCo.

## Questions / follow-ups

- PPO is the RL step in RLHF.
