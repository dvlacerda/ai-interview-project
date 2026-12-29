# Probabilistic versus deterministic outcomes: business rules and AI agents
Source: IBM Technology, [AI Agents vs Business Rules: Which Should Make Decisions?](https://www.youtube.com/watch?v=i1ZmNUbRGD4)

## Key ideas
- A business rule has conditions and an action written by a person: if the order is under 30 days old and not a final sale, approve the refund. (0:40)
- Rules are deterministic. The same input always gives the same output. (2:20)
- An AI agent gets a goal, context and tools, and works out the steps. It is built on an LLM, so its output is probabilistic: the same request can lead to different decisions. (1:20, 3:17)
- Use rules when the logic can be defined in advance and the input is structured, as in loan eligibility or insurance pricing. Benefits: easy to audit, test and run, and no model cost. (4:00)
- Use agents when the input is messy or the case was not anticipated and judgement is needed. (5:00)
- They work well together: rules handle clear cases first because they are cheap and quick; unclear cases go to an agent; its recommendation passes fixed guardrails; high-value cases go to a person. (6:30, 8:42)

## Questions
### B1 | What is the difference between a deterministic and a probabilistic system?
- Expect: deterministic gives the same output for the same input; probabilistic selects from likely outputs, so results can vary.
- Watch for: "probabilistic means random" or "probabilistic means wrong".
### I1 | When would you use business rules instead of an AI agent?
- Expect: clear logic, structured data, need for audit and consistency; for example a credit limit check.
- Watch for: "rules are outdated".
### I2 | Give a decision where an AI agent adds something that rules cannot.
- Expect: unstructured input or an unforeseen case, such as judging a free-text reason for a return.
- Watch for: an example that a simple if-then rule could handle.
### A1 | Design a process for approving expense claims that combines rules, an agent and a person.
- Expect: rules decide clear cases first; the agent handles unclear receipts or explanations; guardrails set limits; a person decides high-value or doubtful claims.
- Watch for: letting the agent have the final word on every claim.
