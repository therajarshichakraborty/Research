# Self-Consistency Improves Chain of Thought Reasoning in Language Models

- **Authors:** Wang, Xuezhi, Wei, Jason, Schuurmans, Dale, Le, Quoc, et al.
- **Year:** 2023
- **Venue:** ICLR
- **Key:** `wang2023self`
- **Tags:** llm, prompting, reasoning

## Summary

Sample several diverse reasoning paths and take the majority answer instead of greedy decoding a single chain of thought.

## Key ideas

- Correct answers are reached by many different paths; errors are less consistent.
- +17.9% absolute on GSM8K with PaLM 540B over plain CoT.
- Unsupervised and requires no extra training, only more inference compute.

## Questions / follow-ups

- Early example of trading inference compute for accuracy.
