# Attention -- from alignment to transformers

1. **Additive attention** (Bahdanau 2015): MLP score between decoder state and each encoder state.
2. **Dot-product attention**: cheaper, uses matrix multiplications; needs 1/sqrt(d_k) scaling at large d_k.
3. **Self-attention** (Vaswani 2017): queries, keys and values all come from the same sequence.
4. **Multi-head**: several attention maps in parallel over projected subspaces.
5. **IO-aware kernels** (FlashAttention): same maths, far less memory traffic.

## Position information

- Sinusoidal (fixed) -> learned absolute -> relative -> rotary (RoPE).
- RoPE makes q.k depend on relative offset only, which is why it extends well.

Related notes: [bahdanau2015neural](../papers/bahdanau2015neural.md), [vaswani2017attention](../papers/vaswani2017attention.md),
[dao2022flashattention](../papers/dao2022flashattention.md), [su2024roformer](../papers/su2024roformer.md)
