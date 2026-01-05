# Neural Machine Translation by Jointly Learning to Align and Translate

- **Authors:** Bahdanau, Dzmitry, Cho, Kyunghyun, Bengio, Yoshua
- **Year:** 2015
- **Venue:** ICLR
- **Key:** `bahdanau2015neural`
- **Tags:** nlp, attention

## Summary

Lets the decoder softly attend over all encoder states instead of a single summary vector, removing the fixed-length bottleneck of seq2seq.

## Key ideas

- Bidirectional RNN encoder gives each position context from both sides.
- Additive (MLP) attention scores every encoder state against the decoder state.
- Alignment matrices are interpretable and roughly monotonic for En-Fr.

## Questions / follow-ups

- Compare additive vs. dot-product attention cost.
