# Efficient Estimation of Word Representations in Vector Space

- **Authors:** Mikolov, Tomas, Chen, Kai, Corrado, Greg, Dean, Jeffrey
- **Year:** 2013
- **Venue:** ICLR Workshop
- **Key:** `mikolov2013efficient`
- **Tags:** nlp, embeddings

## Summary

Introduces CBOW and skip-gram, two shallow log-linear models that learn word vectors from billions of tokens in hours instead of weeks.

## Key ideas

- CBOW predicts a word from its context; skip-gram predicts the context from a word.
- Removing the hidden non-linearity is what makes training on huge corpora feasible.
- Linear regularities emerge: vec(king) - vec(man) + vec(woman) is closest to vec(queen).

## Questions / follow-ups

- How much of the analogy behaviour is an artefact of the evaluation set?

## Revisited -- after A Neural Probabilistic Language Model

- word2vec keeps Bengio et al.'s learned embeddings but removes the hidden layer and the full softmax (negative sampling / hierarchical softmax).

## Revisited -- after GloVe

- GloVe makes the link explicit: these regularities come from log co-occurrence statistics, and skip-gram with negative sampling implicitly factorises a shifted PMI matrix.
