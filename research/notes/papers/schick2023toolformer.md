# Toolformer: Language Models Can Teach Themselves to Use Tools

- **Authors:** Schick, Timo, Dwivedi-Yu, Jane, Dessi, Roberto, Raileanu, Roberta, et al.
- **Year:** 2023
- **Venue:** NeurIPS
- **Key:** `schick2023toolformer`
- **Tags:** llm, agents

## Summary

The model annotates its own training data with API calls (calculator, search, QA, translation, calendar) and keeps only those that reduce loss.

## Key ideas

- Self-supervised: a few demonstrations per tool are enough.
- Filtering by perplexity reduction keeps only helpful calls.
- A 6.7B model with tools beats much larger models on maths and factual QA.

## Questions / follow-ups

- Compare with ReAct, which relies on prompting instead of fine-tuning.
