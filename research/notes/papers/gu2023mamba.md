# Mamba: Linear-Time Sequence Modeling with Selective State Spaces

- **Authors:** Gu, Albert, Dao, Tri
- **Year:** 2023
- **Venue:** arXiv preprint arXiv:2312.00752
- **Key:** `gu2023mamba`
- **Tags:** architecture, efficiency, ssm

## Summary

A state-space model whose parameters depend on the input (selection), with a hardware-aware parallel scan; linear in sequence length.

## Key ideas

- Selectivity lets the model decide what to remember or ignore, fixing a weakness of time-invariant SSMs.
- No attention and no MLP blocks: a single homogeneous Mamba block.
- 5x higher inference throughput than transformers of similar size; competitive LM quality.

## Questions / follow-ups

- Do SSMs match transformers at in-context recall?
