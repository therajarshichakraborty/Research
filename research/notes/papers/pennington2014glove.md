# GloVe: Global Vectors for Word Representation

- **Authors:** Pennington, Jeffrey, Socher, Richard, Manning, Christopher D.
- **Year:** 2014
- **Venue:** EMNLP
- **Key:** `pennington2014glove`
- **Tags:** nlp, embeddings

## Summary

Fits word vectors so that their dot products match log co-occurrence counts, combining global matrix factorisation with local context windows.

## Key ideas

- Ratios of co-occurrence probabilities encode meaning (ice/steam vs solid/gas).
- Weighted least squares down-weights rare and very frequent pairs.
- Trains on the co-occurrence matrix, not on individual windows.

## Questions / follow-ups

- Read Levy & Goldberg (2014) on skip-gram as implicit matrix factorisation.
