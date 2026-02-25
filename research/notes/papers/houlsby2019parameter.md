# Parameter-Efficient Transfer Learning for NLP

- **Authors:** Houlsby, Neil, Giurgiu, Andrei, Jastrzebski, Stanislaw, Morrone, Bruna, et al.
- **Year:** 2019
- **Venue:** ICML
- **Key:** `houlsby2019parameter`
- **Tags:** nlp, fine-tuning, efficiency

## Summary

Inserts small bottleneck adapter layers into each transformer block and trains only those, within 0.4% of full fine-tuning on GLUE.

## Key ideas

- Adapters are initialised near identity so training starts from the base model.
- Only ~3% extra parameters per task; the base model is shared.
- Adds inference latency because adapters sit in the forward path (LoRA avoids this).

## Questions / follow-ups

- Adapters vs LoRA vs prompt tuning trade-offs.
