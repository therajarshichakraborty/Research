# Constitutional AI: Harmlessness from AI Feedback

- **Authors:** Bai, Yuntao, Kadavath, Saurav, Kundu, Sandipan, Askell, Amanda, et al.
- **Year:** 2022
- **Venue:** arXiv preprint arXiv:2212.08073
- **Key:** `bai2022constitutional`
- **Tags:** llm, alignment

## Summary

Uses a short list of written principles to have the model critique and revise its own outputs, then trains with AI-generated preference labels (RLAIF).

## Key ideas

- Supervised stage: generate -> critique against a principle -> revise -> fine-tune on revisions.
- RL stage: a preference model trained on AI comparisons replaces human harmlessness labels.
- Aims for harmless but non-evasive answers that explain objections.

## Questions / follow-ups

- Compare the cost and controllability vs. human-label RLHF.

## Revisited -- after Deep Reinforcement Learning from Human...

- The preference-model structure comes from Christiano et al. (2017); CAI replaces the human labeller with the model guided by principles.
