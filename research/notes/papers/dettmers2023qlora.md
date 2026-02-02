# QLoRA: Efficient Finetuning of Quantized LLMs

- **Authors:** Dettmers, Tim, Pagnoni, Artidoro, Holtzman, Ari, Zettlemoyer, Luke
- **Year:** 2023
- **Venue:** NeurIPS
- **Key:** `dettmers2023qlora`
- **Tags:** llm, efficiency, fine-tuning

## Summary

Back-propagates through a frozen 4-bit quantised model into LoRA adapters, making 65B fine-tuning possible on a single 48 GB GPU.

## Key ideas

- NF4: a 4-bit data type that is information-theoretically optimal for normally distributed weights.
- Double quantisation also quantises the quantisation constants.
- Paged optimisers handle memory spikes from long sequences.

## Questions / follow-ups

- Their finding that data quality beats data quantity for chat fine-tuning is worth testing.
