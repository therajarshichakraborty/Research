# The Power of Scale for Parameter-Efficient Prompt Tuning

- **Authors:** Lester, Brian, Al-Rfou, Rami, Constant, Noah
- **Year:** 2021
- **Venue:** EMNLP
- **Key:** `lester2021power`
- **Tags:** llm, fine-tuning, efficiency

## Summary

Learns a few soft prompt embeddings prepended to the input while freezing the model; the gap to full fine-tuning closes as models grow.

## Key ideas

- At ~10B parameters, prompt tuning matches full fine-tuning on SuperGLUE.
- One frozen model can serve many tasks in a single mixed batch.
- More robust to domain shift than full fine-tuning.

## Questions / follow-ups

- Completes the adapters / prompt tuning / LoRA comparison.
