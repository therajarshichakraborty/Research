# Pre-training objectives for language models

| Objective | Model | Learns from | Good at |
|---|---|---|---|
| Causal LM (next token) | GPT-1/2/3 | every token | generation, prompting |
| Bidirectional LM features | ELMo | every token (two LSTMs) | contextual embeddings |
| Masked LM | BERT, RoBERTa | ~15% masked tokens | classification, extraction |
| Span corruption | T5 | corrupted spans | text-to-text tasks |
| Denoising (infilling, permutation) | BART | corrupted document | summarisation |
| Replaced token detection | ELECTRA | every token | compute-efficient encoders |

## Takeaways

- Sample efficiency differs a lot: ELECTRA and causal LM use every position; MLM wastes most of them.
- At large scale, simple causal LM won because it unifies everything as generation.
- Training data size and length often matter more than the objective (RoBERTa).

Related notes: [radford2018improving](../papers/radford2018improving.md), [peters2018deep](../papers/peters2018deep.md),
[devlin2019bert](../papers/devlin2019bert.md), [raffel2020exploring](../papers/raffel2020exploring.md),
[lewis2020bart](../papers/lewis2020bart.md), [clark2020electra](../papers/clark2020electra.md)
