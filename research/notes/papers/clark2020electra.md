# ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators

- **Authors:** Clark, Kevin, Luong, Minh-Thang, Le, Quoc V., Manning, Christopher D.
- **Year:** 2020
- **Venue:** ICLR
- **Key:** `clark2020electra`
- **Tags:** nlp, pretraining, efficiency

## Summary

Trains the encoder to detect which tokens were replaced by a small generator, learning from every position instead of only the masked 15%.

## Key ideas

- Replaced token detection is far more sample-efficient than masked LM.
- ELECTRA-small trained on one GPU for 4 days beats GPT-1 on GLUE.
- The generator is trained with MLM, not adversarially.

## Questions / follow-ups

- Pre-training objectives deserve a topic note.
