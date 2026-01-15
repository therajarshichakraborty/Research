# Scaling Laws for Neural Language Models

- **Authors:** Kaplan, Jared, McCandlish, Sam, Henighan, Tom, Brown, Tom B., et al.
- **Year:** 2020
- **Venue:** arXiv preprint arXiv:2001.08361
- **Key:** `kaplan2020scaling`
- **Tags:** llm, scaling

## Summary

Cross-entropy loss follows smooth power laws in parameters, data and compute over many orders of magnitude.

## Key ideas

- Architecture details (depth vs width) matter little compared to total non-embedding parameters.
- Larger models are more sample-efficient -- reach the same loss with fewer tokens.
- Their compute-optimal recipe favoured growing parameters faster than data.

## Questions / follow-ups

- Chinchilla revisits the parameter/data trade-off.
