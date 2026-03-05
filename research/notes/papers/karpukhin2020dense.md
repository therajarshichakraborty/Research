# Dense Passage Retrieval for Open-Domain Question Answering

- **Authors:** Karpukhin, Vladimir, Oguz, Barlas, Min, Sewon, Lewis, Patrick, et al.
- **Year:** 2020
- **Venue:** EMNLP
- **Key:** `karpukhin2020dense`
- **Tags:** nlp, retrieval

## Summary

A BERT bi-encoder for questions and passages, trained with in-batch negatives, beats BM25 for open-domain QA retrieval.

## Key ideas

- In-batch negatives make training efficient; one BM25 hard negative helps further.
- Passages are pre-encoded and searched with maximum inner product (FAISS).
- 9-19% absolute gains in top-20 retrieval accuracy over BM25.

## Questions / follow-ups

- Could a small bi-encoder search my own notes?
