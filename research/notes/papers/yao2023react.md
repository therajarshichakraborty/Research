# ReAct: Synergizing Reasoning and Acting in Language Models

- **Authors:** Yao, Shunyu, Zhao, Jeffrey, Yu, Dian, Du, Nan, et al.
- **Year:** 2023
- **Venue:** ICLR
- **Key:** `yao2023react`
- **Tags:** llm, agents, reasoning

## Summary

Prompts the model to interleave free-form reasoning traces with actions such as Wikipedia search, using observations to update its plan.

## Key ideas

- Reasoning helps plan and handle exceptions; actions ground the reasoning in external facts.
- Reduces hallucination compared with chain-of-thought alone on HotpotQA and FEVER.
- Strong on interactive environments (ALFWorld, WebShop) with one or two examples.

## Questions / follow-ups

- The basic loop behind most LLM agents.
