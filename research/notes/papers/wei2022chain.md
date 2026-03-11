# Chain-of-Thought Prompting Elicits Reasoning in Large Language Models

- **Authors:** Wei, Jason, Wang, Xuezhi, Schuurmans, Dale, Bosma, Maarten, et al.
- **Year:** 2022
- **Venue:** NeurIPS
- **Key:** `wei2022chain`
- **Tags:** llm, prompting, reasoning

## Summary

Few-shot exemplars that include intermediate reasoning steps substantially improve multi-step arithmetic and commonsense reasoning.

## Key ideas

- The benefit is emergent: it appears only in models around 100B parameters.
- Large gains on GSM8K with PaLM 540B.
- Reasoning traces are not guaranteed to be faithful to the model's actual computation.

## Questions / follow-ups

- Self-consistency (sample many chains, majority vote) is the natural next read.

## Revisited -- after Self-Consistency Improves Chain of Thought...

- Self-consistency: sample many chains and majority-vote the final answer -- large gains on GSM8K with no training.

## Revisited -- after ReAct

- ReAct grounds chain-of-thought by interleaving actions (search, lookup) with reasoning, which reduces hallucinated facts.
