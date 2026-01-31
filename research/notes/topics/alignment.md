# Aligning language models -- methods I have read so far

| Method | Signal | Paper |
|---|---|---|
| Supervised fine-tuning | human demonstrations | InstructGPT (stage 1) |
| RLHF | human preference rankings -> reward model -> PPO | InstructGPT |
| Constitutional AI / RLAIF | written principles + AI feedback | Bai et al. 2022 |
| Prompting (CoT) | no training, exemplars only | Wei et al. 2022 |

## Open questions for me

- How robust are reward models to optimisation pressure (reward hacking)?
- How should the principles / labeler instructions themselves be chosen and audited?
- Direct preference optimisation avoids the RL loop -- read DPO next.

Related notes: [ouyang2022training](../papers/ouyang2022training.md), [bai2022constitutional](../papers/bai2022constitutional.md)
