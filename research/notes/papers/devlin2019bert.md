# BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding

- **Authors:** Devlin, Jacob, Chang, Ming-Wei, Lee, Kenton, Toutanova, Kristina
- **Year:** 2019
- **Venue:** NAACL
- **Key:** `devlin2019bert`
- **Tags:** nlp, transformers, pretraining

## Summary

Pre-trains a bidirectional transformer encoder with masked language modelling and next-sentence prediction, then fine-tunes it for each task.

## Key ideas

- Mask 15% of tokens (80% [MASK], 10% random, 10% unchanged) to reduce pretrain/finetune mismatch.
- One architecture fine-tuned with a small head set SOTA on GLUE, SQuAD and SWAG.
- [CLS] token representation is used for sentence-level classification.

## Questions / follow-ups

- RoBERTa shows NSP is not needed.

## Revisited -- after ELECTRA

- MLM only learns from the ~15% masked positions; ELECTRA's replaced-token detection learns from all of them and is much more compute-efficient.
