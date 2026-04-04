# A Mathematical Framework for Transformer Circuits

- **Authors:** Elhage, Nelson, Nanda, Neel, Olsson, Catherine, Henighan, Tom, et al.
- **Year:** 2021
- **Venue:** Transformer Circuits Thread
- **Key:** `elhage2021mathematical`
- **Tags:** interpretability, transformers

## Summary

Reverse-engineers small attention-only transformers by treating the residual stream as a communication channel that heads read from and write to.

## Key ideas

- Attention heads decompose into QK (where to attend) and OV (what to move) circuits.
- Zero-layer models learn bigram statistics; one-layer models learn skip-trigrams.
- Two-layer models compose heads to form induction heads.

## Questions / follow-ups

- Read the induction heads follow-up.
