# Direct Preference Optimization: Your Language Model is Secretly a Reward Model

- **Authors:** Rafailov, Rafael, Sharma, Archit, Mitchell, Eric, Ermon, Stefano, et al.
- **Year:** 2023
- **Venue:** NeurIPS
- **Key:** `rafailov2023direct`
- **Tags:** llm, alignment, rlhf

## Summary

Shows the KL-constrained RLHF objective has a closed-form optimal policy, so preferences can be fit with a simple classification loss on the policy itself.

## Key ideas

- No separate reward model and no RL sampling loop.
- Loss: logistic on the difference of policy/reference log-ratios for chosen vs rejected answers.
- Matches or beats PPO-based RLHF on sentiment, summarisation and dialogue.

## Questions / follow-ups

- Write up RLHF vs DPO.
