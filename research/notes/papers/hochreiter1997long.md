# Long Short-Term Memory

- **Authors:** Hochreiter, Sepp, Schmidhuber, Jurgen
- **Year:** 1997
- **Venue:** Neural Computation
- **Key:** `hochreiter1997long`
- **Tags:** rnn, architecture

## Summary

Introduces the LSTM cell, whose gated, additive memory lets gradients flow over hundreds of time steps.

## Key ideas

- The constant error carousel: a self-connected cell with weight 1 avoids vanishing gradients.
- Input and output gates control what is written to and read from the cell (forget gate came later, Gers et al. 2000).
- Solved synthetic long-lag tasks that plain RNNs could not.

## Questions / follow-ups

- How much of the transformer's advantage is parallelism rather than modelling power?
