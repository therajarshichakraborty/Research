# Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer

- **Authors:** Raffel, Colin, Shazeer, Noam, Roberts, Adam, Lee, Katherine, et al.
- **Year:** 2020
- **Venue:** Journal of Machine Learning Research
- **Key:** `raffel2020exploring`
- **Tags:** nlp, pretraining

## Summary

T5 casts every NLP task as text-to-text and runs a large systematic study of objectives, architectures, data and scale.

## Key ideas

- Span corruption objective works better than plain token masking.
- Introduces C4, a cleaned Common Crawl corpus.
- Encoder-decoder beat decoder-only at equal compute in their setting.

## Questions / follow-ups

- The ablation tables are a great reference -- reuse them when designing experiments.

## Revisited -- after BART

- BART and T5 are both denoising encoder-decoders; BART uses richer corruptions (text infilling, sentence permutation).
