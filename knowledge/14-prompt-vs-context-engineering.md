# Prompt engineering versus context engineering
Source: IBM Technology, [Context Engineering vs. Prompt Engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8)

## Key ideas
- Prompt engineering is wording the instruction: directions, examples and format. (0:00)
- Context engineering is the wider task of assembling everything the model sees when it answers: prompts, retrieved documents, memory and tools. Prompt engineering is part of it. (0:20)
- Example: an agent asked to book a hotel in Paris chose Paris, Kentucky. With the calendar or the conference page it could have found the right city; with the travel policy it would not have booked at €900 a night. (1:02)
- Prompt techniques: give a role, show two or three examples (few-shot), ask for step-by-step reasoning (chain of thought), set limits. (2:30)
- Context components: short-term and long-term memory, state (where are we in the process?), RAG, tools with clear descriptions. (4:16)
- A final prompt may be about 80% dynamic content and 20% fixed instructions. (6:50)
- Summary: prompt engineering gives better questions, context engineering gives better systems. (7:05)

## Questions
### B1 | What is prompt engineering? Name two techniques.
- Expect: wording the input to steer the model; two of role, few-shot examples, chain of thought, constraints.
- Watch for: confusing it with training or programming the model.
### I1 | How does context engineering differ from prompt engineering?
- Expect: context engineering covers everything the model receives, including documents, memory, state and tools; the prompt is one part.
- Watch for: "it is just a longer prompt".
### A1 | An assistant that books travel keeps breaking company policy. Is this a prompt problem or a context problem?
- Expect: mainly context; it needs the policy, the budget and the calendar, plus a check before booking; better wording alone cannot supply missing facts.
- Watch for: solving it only by writing "follow the policy".
