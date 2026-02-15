# Deep Contextualized Word Representations

- **Authors:** Peters, Matthew E., Neumann, Mark, Iyyer, Mohit, Gardner, Matt, et al.
- **Year:** 2018
- **Venue:** NAACL
- **Key:** `peters2018deep`
- **Tags:** nlp, embeddings, pretraining

## Summary

ELMo: word vectors are functions of the whole sentence, computed from a bidirectional LSTM language model.

## Key ideas

- A task-specific learned weighting mixes all biLM layers.
- Lower layers capture syntax, higher layers capture word sense.
- Dropped into existing models, it improved six benchmark tasks.

## Questions / follow-ups

- The bridge between static embeddings and full fine-tuning.
