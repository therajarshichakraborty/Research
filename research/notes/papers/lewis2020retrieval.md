# Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

- **Authors:** Lewis, Patrick, Perez, Ethan, Piktus, Aleksandra, Petroni, Fabio, et al.
- **Year:** 2020
- **Venue:** NeurIPS
- **Key:** `lewis2020retrieval`
- **Tags:** nlp, retrieval

## Summary

Combines a dense retriever (DPR) over Wikipedia with a BART generator, marginalising over retrieved passages.

## Key ideas

- RAG-Sequence uses one passage per output; RAG-Token can switch passages per token.
- The document index can be swapped to update knowledge without retraining.
- Generations are more factual and specific than a parametric-only BART.

## Questions / follow-ups

- Relevant for my own literature-search tooling: retrieval over my notes.

## Revisited -- after Dense Passage Retrieval for Open-Domain...

- RAG's retriever is DPR: a BERT bi-encoder trained with in-batch negatives, much better than BM25 for top-20 recall.
