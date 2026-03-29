# Layer Normalization

- **Authors:** Ba, Jimmy Lei, Kiros, Jamie Ryan, Hinton, Geoffrey E.
- **Year:** 2016
- **Venue:** arXiv preprint arXiv:1607.06450
- **Key:** `ba2016layer`
- **Tags:** optimization, normalization

## Summary

Normalises across the features of a single example rather than across the batch, so it works identically at train and test time and for RNNs.

## Key ideas

- No dependence on batch size -- important for sequence models and small-batch training.
- Became the default normalisation inside transformers (pre-LN vs post-LN placement matters).
- Same per-example statistics at every time step of an RNN.

## Questions / follow-ups

- Look at RMSNorm, which drops the mean-centring.

## Revisited -- after Root Mean Square Layer Normalization

- RMSNorm drops the mean subtraction and keeps only rescaling: cheaper and just as good, which is why LLaMA uses it.
