# Training Compute-Optimal Large Language Models

- **Authors:** Hoffmann, Jordan, Borgeaud, Sebastian, Mensch, Arthur, Buchatskaya, Elena, et al.
- **Year:** 2022
- **Venue:** NeurIPS
- **Key:** `hoffmann2022training`
- **Tags:** llm, scaling

## Summary

For a fixed compute budget, parameters and training tokens should be scaled in equal proportion; Chinchilla (70B, 1.4T tokens) beats Gopher (280B).

## Key ideas

- Three independent estimation methods agree on roughly 20 tokens per parameter.
- Most large models of the time were undertrained.
- Smaller compute-optimal models are also cheaper at inference time.

## Questions / follow-ups

- Inference cost makes 'over-training' small models rational (see LLaMA).
