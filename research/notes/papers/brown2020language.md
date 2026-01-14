# Language Models are Few-Shot Learners

- **Authors:** Brown, Tom B., Mann, Benjamin, Ryder, Nick, Subbiah, Melanie, et al.
- **Year:** 2020
- **Venue:** NeurIPS
- **Key:** `brown2020language`
- **Tags:** nlp, llm

## Summary

GPT-3 (175B) shows that scale enables in-context learning: tasks are specified with a few examples in the prompt, without gradient updates.

## Key ideas

- Zero-, one- and few-shot evaluation; the gap between them grows with model size.
- Strong on translation and QA, weaker on comparison tasks like WiC and ANLI.
- Careful discussion of benchmark contamination from web-scale data.

## Questions / follow-ups

- What exactly is learned 'in context'? Look at induction-head work.
