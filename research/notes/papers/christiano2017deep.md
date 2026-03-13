# Deep Reinforcement Learning from Human Preferences

- **Authors:** Christiano, Paul F., Leike, Jan, Brown, Tom, Martic, Miljan, et al.
- **Year:** 2017
- **Venue:** NeurIPS
- **Key:** `christiano2017deep`
- **Tags:** rl, alignment, rlhf

## Summary

Learns a reward model from human comparisons of short trajectory clips and optimises a policy against it.

## Key ideas

- Needs feedback on less than 1% of the agent's interactions.
- Learns novel behaviours (a backflip) that are hard to specify as a reward.
- Reward model and policy are trained together, asynchronously.

## Questions / follow-ups

- The origin of the reward-model step in RLHF.
