# Agent skills
Source: IBM Technology, [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q)

## Key ideas
- Agents know many facts but lack procedural knowledge: how a specific job is done, step by step. Skills supply it. (0:30)
- A skill is a folder with a `SKILL.md` file. The front matter must have a name and a description. The body holds the instructions. (1:40, 2:13)
- The description is the trigger: it tells the agent when the skill applies. (2:25)
- Optional folders: scripts, references and assets. (3:35)
- Progressive disclosure has three tiers: names and descriptions at the start, the full instructions when a request matches, other files only when needed. This saves context. (4:30)
- Comparison: MCP gives access to tools, RAG gives facts, fine-tuning changes the model's weights, skills give procedures. (6:26)
- Skills are an open standard used by several platforms. (8:37)
- Skills can run scripts on the user's machine, so review them like any other software before use. (10:20)

## Questions
### B1 | What is an agent skill, and what file defines it?
- Expect: a set of instructions for doing a specific task, in a folder with a `SKILL.md` file.
- Watch for: "a new ability trained into the model".
### I1 | Why is the description in a SKILL.md file so important?
- Expect: the agent reads it first to decide whether the skill applies; a vague description means it is not used or is used wrongly.
- Watch for: "it is only documentation for people".
### I2 | What is progressive disclosure?
- Expect: loading only names and descriptions first, then full instructions, then extra files when needed, to save context.
- Watch for: loading all skills at the start.
### A1 | A finance team wants an agent to prepare the month-end report correctly every time. Compare a skill, RAG and fine-tuning for this.
- Expect: a skill for the procedure, RAG for facts such as policies, fine-tuning costly and hard to update; a skill plus data access fits best.
- Watch for: treating the three as interchangeable.
