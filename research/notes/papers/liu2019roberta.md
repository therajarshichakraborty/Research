# RoBERTa: A Robustly Optimized BERT Pretraining Approach

- **Authors:** Liu, Yinhan, Ott, Myle, Goyal, Naman, Du, Jingfei, et al.
- **Year:** 2019
- **Venue:** arXiv preprint arXiv:1907.11692
- **Key:** `liu2019roberta`
- **Tags:** nlp, pretraining

## Summary

A replication study showing BERT was significantly undertrained; with more data, bigger batches and longer training it matches later models.

## Key ideas

- Dynamic masking: a new mask each time a sequence is seen.
- Removing next-sentence prediction does not hurt and often helps.
- Data size and training length matter more than many architectural tweaks.

## Questions / follow-ups

- Good reminder to check baselines are properly tuned before claiming gains.
