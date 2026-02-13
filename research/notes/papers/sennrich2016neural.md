# Neural Machine Translation of Rare Words with Subword Units

- **Authors:** Sennrich, Rico, Haddow, Barry, Birch, Alexandra
- **Year:** 2016
- **Venue:** ACL
- **Key:** `sennrich2016neural`
- **Tags:** nlp, tokenization

## Summary

Adapts byte-pair encoding to segment words into subword units, giving an open vocabulary for translation.

## Key ideas

- Start from characters and repeatedly merge the most frequent adjacent pair.
- Rare and unseen words (names, compounds) are translated piece by piece.
- Joint BPE over source and target improves transliteration consistency.

## Questions / follow-ups

- Tokenisation choices still cause odd LLM failures (spelling, arithmetic).
