# Mechanistic interpretability -- first notes

- **Residual stream**: every layer reads from and writes to a shared vector space; it is the model's communication bus.
- **QK / OV circuits**: an attention head = where to attend (QK) x what to move (OV).
- **Induction heads**: a previous-token head + an induction head implement [A][B] ... [A] -> predict [B].
- **Phase change**: induction heads appear abruptly during training, together with a jump in in-context learning.

## Open questions

- Do these mechanisms explain in-context learning in large models, or only part of it?
- How do circuits change when MLP layers are included (superposition)?

Related notes: [elhage2021mathematical](../papers/elhage2021mathematical.md), [olsson2022context](../papers/olsson2022context.md)
