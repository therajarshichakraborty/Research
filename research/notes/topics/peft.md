# Parameter-efficient fine-tuning

| Method | Trainable params | Inference overhead | Memory for 65B |
|---|---|---|---|
| Full fine-tuning | 100% | none | > 780 GB |
| LoRA | ~0.01-1% | none after merge | still needs fp16 base |
| QLoRA | ~0.01-1% | dequant cost | < 48 GB |

## Notes

- LoRA's zero-initialised B makes it a safe drop-in: step 0 equals the base model.
- Rank is rarely the bottleneck; which matrices you adapt matters more.
- QLoRA's gains come from three independent pieces (NF4, double quantisation, paged optimisers).

Related notes: [hu2022lora](../papers/hu2022lora.md), [dettmers2023qlora](../papers/dettmers2023qlora.md)
