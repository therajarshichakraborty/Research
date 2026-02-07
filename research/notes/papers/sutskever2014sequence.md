# Sequence to Sequence Learning with Neural Networks

- **Authors:** Sutskever, Ilya, Vinyals, Oriol, Le, Quoc V.
- **Year:** 2014
- **Venue:** NeurIPS
- **Key:** `sutskever2014sequence`
- **Tags:** nlp, rnn

## Summary

A deep LSTM encoder compresses the source sentence into a fixed vector and a second LSTM decodes the translation; strong results on WMT'14 En-Fr.

## Key ideas

- Reversing the source sentence shortens early dependencies and noticeably helps optimisation.
- Beam search with a small beam already gives most of the gain.
- The fixed-size bottleneck hurts on long sentences -- the motivation for attention.

## Questions / follow-ups

- Read Bahdanau et al. next for the attention fix.

## Revisited -- after Long Short-Term Memory

- The deep encoder only trains because of LSTM gating: the additive cell update (constant error carousel) avoids vanishing gradients over long sentences.
