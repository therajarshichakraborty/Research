# Efficient Memory Management for Large Language Model Serving with PagedAttention

- **Authors:** Kwon, Woosuk, Li, Zhuohan, Zhuang, Siyuan, Sheng, Ying, et al.
- **Year:** 2023
- **Venue:** SOSP
- **Key:** `kwon2023efficient`
- **Tags:** llm, systems, efficiency

## Summary

vLLM stores the KV cache in fixed-size blocks, like virtual memory pages, eliminating fragmentation and enabling sharing between sequences.

## Key ideas

- Existing systems waste 60-80% of KV-cache memory to fragmentation and over-reservation.
- Copy-on-write block sharing makes parallel sampling and beam search cheap.
- 2-4x throughput over prior serving systems at the same latency.

## Questions / follow-ups

- Serving cost is dominated by memory, not FLOPs.
