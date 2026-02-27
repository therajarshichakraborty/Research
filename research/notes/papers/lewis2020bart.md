# BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension

- **Authors:** Lewis, Mike, Liu, Yinhan, Goyal, Naman, Ghazvininejad, Marjan, et al.
- **Year:** 2020
- **Venue:** ACL
- **Key:** `lewis2020bart`
- **Tags:** nlp, pretraining

## Summary

A denoising autoencoder with a bidirectional encoder and autoregressive decoder, pre-trained by corrupting text and reconstructing it.

## Key ideas

- Text infilling (replace spans with one mask token) plus sentence permutation works best.
- Strong on summarisation and generation while matching RoBERTa on comprehension.
- Generalises BERT (encoder) and GPT (decoder) in one model.

## Questions / follow-ups

- BART is the generator inside RAG.
