# Hallucinations
Source: IBM Technology, [Why Large Language Models Hallucinate](https://www.youtube.com/watch?v=cfqtFvWOfg0)

## Key ideas
- A hallucination is output that departs from facts or from the logic of the context. It ranges from small inconsistencies to complete invention. (1:30)
- Types: contradiction of an earlier sentence, contradiction of the prompt, factual error, and irrelevant or nonsensical content. (2:00)
- Causes: training data with errors or gaps, the way text is generated (trade-offs such as fluency against accuracy), and unclear or contradictory input. (3:40)
- Users can reduce them with clear and specific prompts, a lower temperature, and several examples in the prompt (multi-shot prompting). (6:40)
- Temperature controls randomness. Low gives focused output; high gives more varied output and more room for hallucination. (7:40)
- Example: 54 million km is roughly the distance to Mars at its closest, not to the Moon (about 384,000 km). (0:20)
- Beyond the video: a temperature of zero does not guarantee truth. The most likely answer can still be wrong.

## Questions
### B1 | What is an LLM hallucination? Give an example.
- Expect: fluent output that is false, unsupported or contradicts the context, with an example such as an invented source or figure.
- Watch for: calling any poorly written answer a hallucination.
### I1 | Name two causes of hallucinations and one way for a user to reduce each.
- Expect: for example unclear input → a specific prompt with context; knowledge gaps → supply the document or use RAG; random generation → lower temperature.
- Watch for: "buy a bigger model" as the only answer.
### I2 | What does the temperature setting do?
- Expect: controls randomness in choosing tokens; low is more focused, high more varied.
- Watch for: "it controls accuracy directly".
### A1 | You use an LLM to draft the notes to a company's accounts. How would you stop a hallucinated figure from reaching the final version?
- Expect: give it the source figures, ask it to cite where each number comes from, check numbers by code or against the ledger, and have a person approve.
- Watch for: relying only on telling the model not to hallucinate.
