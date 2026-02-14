# Improving Language Understanding by Generative Pre-Training

- **Authors:** Radford, Alec, Narasimhan, Karthik, Salimans, Tim, Sutskever, Ilya
- **Year:** 2018
- **Venue:** OpenAI technical report
- **Key:** `radford2018improving`
- **Tags:** nlp, llm, pretraining

## Summary

GPT-1: pre-train a transformer decoder as a language model on BooksCorpus, then fine-tune it with task-specific input formats.

## Key ideas

- Traversal-style input transformations turn structured tasks into token sequences.
- An auxiliary LM loss during fine-tuning helps on larger datasets.
- Improved the state of the art on 9 of 12 benchmarks.

## Questions / follow-ups

- Contrast decoder-only GPT with encoder-only BERT a few months later.
