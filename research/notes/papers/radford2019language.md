# Language Models are Unsupervised Multitask Learners

- **Authors:** Radford, Alec, Wu, Jeffrey, Child, Rewon, Luan, David, et al.
- **Year:** 2019
- **Venue:** OpenAI technical report
- **Key:** `radford2019language`
- **Tags:** nlp, llm

## Summary

GPT-2: a 1.5B-parameter decoder-only LM trained on WebText performs many tasks zero-shot, just by conditioning on a prompt.

## Key ideas

- Task specification can be expressed in natural language -- p(output | input, task).
- WebText: outbound Reddit links with >=3 karma as a cheap quality filter.
- Zero-shot performance keeps improving log-linearly with model size.

## Questions / follow-ups

- Staged release was an early example of thinking about misuse.

## Revisited -- after Improving Language Understanding by...

- GPT-1 -> GPT-2: same decoder-only recipe at ~10x scale, and the emphasis shifts from fine-tuning to zero-shot prompting.
