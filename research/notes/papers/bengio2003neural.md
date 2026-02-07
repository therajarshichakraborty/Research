# A Neural Probabilistic Language Model

- **Authors:** Bengio, Yoshua, Ducharme, Rejean, Vincent, Pascal, Jauvin, Christian
- **Year:** 2003
- **Venue:** Journal of Machine Learning Research
- **Key:** `bengio2003neural`
- **Tags:** nlp, embeddings

## Summary

Learns a distributed representation for each word jointly with a neural n-gram language model, fighting the curse of dimensionality.

## Key ideas

- Similar words get similar vectors, so probability mass generalises to unseen word sequences.
- Beat smoothed n-gram models in perplexity on Brown and AP News.
- The softmax over the full vocabulary was the computational bottleneck.

## Questions / follow-ups

- word2vec is essentially this idea with the expensive parts removed.
