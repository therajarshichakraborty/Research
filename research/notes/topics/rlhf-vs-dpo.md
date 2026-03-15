# RLHF vs DPO

## RLHF (Christiano 2017 -> InstructGPT 2022)

1. Collect pairwise preferences between model outputs.
2. Fit a reward model r(x, y) with a Bradley-Terry loss.
3. Optimise the policy with PPO to maximise r minus a KL penalty to the reference model.

## DPO (Rafailov 2023)

The KL-regularised objective has the closed-form optimum
pi*(y|x) proportional to pi_ref(y|x) exp(r(x, y) / beta), so the reward can be written in terms of the policy.
Substituting it into the Bradley-Terry loss gives a direct loss on the policy:

    L = -log sigmoid(beta * [log pi(y_w|x)/pi_ref(y_w|x) - log pi(y_l|x)/pi_ref(y_l|x)])

| | RLHF (PPO) | DPO |
|---|---|---|
| Models in memory | policy, reference, reward, value | policy, reference |
| Sampling during training | yes | no (offline pairs) |
| Hyper-parameter sensitivity | high | low |
| Can use fresh on-policy data | yes | not directly |

Related notes: [christiano2017deep](../papers/christiano2017deep.md), [schulman2017proximal](../papers/schulman2017proximal.md),
[ouyang2022training](../papers/ouyang2022training.md), [rafailov2023direct](../papers/rafailov2023direct.md)
