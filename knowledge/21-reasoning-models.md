# Large reasoning models
Source: IBM Technology, [What Are Large Reasoning Models?](https://www.youtube.com/watch?v=enLbj0igyx4)

## Key ideas
- A large reasoning model (LRM) still predicts tokens, but it plans, weighs options and checks its work before the final answer. (0:20)
- It usually starts from a pre-trained LLM. It is then tuned on logic, maths and coding problems with worked reasoning, and trained with reinforcement learning. Rewards come from people or from process reward models that judge each step. (2:06, 3:40)
- Distillation: a larger teacher model's reasoning is used to train a smaller one. (4:40)
- Inference-time compute can be varied. More thinking may mean several chains of thought, backtracking or calls to tools. (5:20)
- Benefits: better on multi-step logic and planning, and less need for prompt tricks. Costs: more computation, higher price and slower replies. (6:40, 7:13)
- For simple tasks, such as a social-media post, a regular or smaller LLM is often the better choice. (1:06)

## Questions
### B1 | How does a reasoning model differ from a regular LLM?
- Expect: it works through intermediate steps and checks before it answers, at the cost of time and money.
- Watch for: "it does not predict tokens".
### I1 | Name one task that suits a reasoning model and one that does not, and explain why.
- Expect: complex multi-step analysis versus a simple text or classification; weigh accuracy against cost and delay.
- Watch for: "always use the reasoning model".
### A1 | How is a reasoning model trained to reason?
- Expect: pre-training, then tuning on problems with worked reasoning, then reinforcement learning with rewards; possibly distillation from a larger model.
- Watch for: "it is only prompted to think step by step".
