# The four types of agent memory
Source: IBM Technology, [The Four Types of Memory Every AI Agent Needs](https://www.youtube.com/watch?v=BacJ6sEhqMo)

## Key ideas
- The four types come from CoALA (Cognitive Architectures for Language Agents), a framework from Princeton. (1:40)
- Working memory is the context window: quick, limited and gone when the session ends, like RAM. (2:09)
- Semantic memory is knowledge: facts, rules and conventions. It can be a vector database or simply a markdown file loaded at the start. (3:13)
- Procedural memory is how to do things, for example `SKILL.md` files. (4:50)
- Episodic memory records what happened before and what was learned, ideally distilled and not as full transcripts. It is the hardest to get right, because the agent must decide what to forget. (6:27, 7:37)
- Not every agent needs all four. A thermostat needs only working memory; a password-reset agent also needs procedural memory; a coding agent needs all four. (8:20)

## Questions
### B1 | What is working memory in an AI agent?
- Expect: the context window, holding what the agent can see now; limited and temporary.
- Watch for: confusing it with stored long-term data.
### I1 | Name the four types of agent memory with an example of each.
- Expect: working (current conversation), semantic (company rules), procedural (skills), episodic (past sessions).
- Watch for: swapping semantic and episodic.
### A1 | Which types of memory would an accounts-payable assistant need, and what should it forget?
- Expect: working, semantic (supplier rules), procedural (approval steps) and perhaps episodic (past exceptions); outdated rules and unneeded personal data should go.
- Watch for: "store everything forever".
