# LoRA: Low-Rank Adaptation of Large Language Models

- **Authors:** Hu, Edward J., Shen, Yelong, Wallis, Phillip, Allen-Zhu, Zeyuan, et al.
- **Year:** 2022
- **Venue:** ICLR
- **Key:** `hu2022lora`
- **Tags:** llm, efficiency, fine-tuning

## Summary

Freezes pre-trained weights and learns a low-rank update W + BA for selected matrices, cutting trainable parameters by orders of magnitude.

## Key ideas

- B is initialised to zero so training starts exactly from the pre-trained model.
- Update can be merged into W after training: no extra inference latency.
- Very small ranks (r = 1-8) on attention projections are often enough.

## Questions / follow-ups

- QLoRA combines this with 4-bit quantisation of the frozen base.
