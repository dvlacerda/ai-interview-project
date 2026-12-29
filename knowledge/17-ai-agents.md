# AI agents
Source: IBM Technology, [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI)

## Key ideas
- A model alone is limited to its training data and is hard to adapt. A compound AI system adds components such as databases, tools and checks. RAG is a common example. (0:20, 2:13)
- Control logic is the path a system follows to answer. In most compound systems a person programs it. In an agent, an LLM decides the path. (4:18)
- Agents have three capabilities: reasoning (planning), acting (through tools) and memory (its own working notes and past conversations). (6:10)
- ReAct combines reasoning and acting: plan, act, observe the result, then revise or answer. (8:00)
- Use a fixed program for narrow, well-defined problems, because it is more efficient. Use an agent for complex and varied tasks where nobody can program every path. (10:40)
- A human in the loop is still needed in most cases. (12:00)

## Questions
### B1 | What makes an AI agent different from a chatbot that only answers questions?
- Expect: an agent plans steps, uses tools to act and can use memory; the LLM decides the path.
- Watch for: "an agent is a smarter chatbot" with no mention of actions.
### I1 | What are the three capabilities of an LLM agent?
- Expect: reasoning, acting with tools, memory.
- Watch for: listing model size or speed.
### I2 | Explain the ReAct loop with a business example.
- Expect: reason/plan → act with a tool → observe → adjust or answer, illustrated by a concrete task.
- Watch for: leaving out the observation step.
### A1 | A company wants an agent to answer one fixed question about remaining holiday days. What would you advise?
- Expect: a fixed program or simple RAG system is cheaper and more predictable; an agent suits varied, complex tasks.
- Watch for: choosing an agent because it is newer.
