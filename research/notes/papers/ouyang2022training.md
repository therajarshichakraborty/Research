# Training language models to follow instructions with human feedback

- **Authors:** Ouyang, Long, Wu, Jeff, Jiang, Xu, Almeida, Diogo, et al.
- **Year:** 2022
- **Venue:** NeurIPS
- **Key:** `ouyang2022training`
- **Tags:** llm, alignment, rlhf

## Summary

InstructGPT: supervised fine-tuning on demonstrations, a reward model from human rankings, then PPO against that reward.

## Key ideas

- Labelers preferred 1.3B InstructGPT outputs over 175B GPT-3.
- Mixing in pre-training gradients (PPO-ptx) reduces the 'alignment tax' on benchmarks.
- Improvements in truthfulness and toxicity, but bias is largely unchanged.

## Questions / follow-ups

- Whose preferences are being aligned to? The labeler pool section is worth re-reading.

## Revisited -- after Proximal Policy Optimization Algorithms

- The RL step is PPO's clipped objective plus a per-token KL penalty to the SFT policy, which keeps the model close to its starting point.
