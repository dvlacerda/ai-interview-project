# Evaluating AI output: LLM as a judge
Source: IBM Technology, [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y)

## Key ideas
- An LLM can evaluate the output of other LLMs when checking by hand takes too long. (0:00)
- Direct assessment scores each output against a rubric. Pairwise comparison asks which of two outputs is better; many comparisons can be turned into a ranking. (0:40)
- In IBM's EvalAssist research about half of participants preferred direct assessment, about a quarter pairwise, and the rest a combination. (2:06)
- Benefits: scale, flexible criteria, and judgement on subjective qualities where metrics such as BLEU and ROUGE, which compare word overlap with a reference, do not work. (2:40)
- Biases: positional (favours a position), verbosity (favours length) and self-enhancement (favours its own output). (3:50)
- One check is to swap positions and see whether the verdict changes. (5:14)

## Questions
### B1 | What does "LLM as a judge" mean?
- Expect: using an LLM to evaluate the output of an AI system, for example against a rubric.
- Watch for: "the model grades itself during training".
### I1 | Compare direct assessment with pairwise comparison.
- Expect: a rubric for each output versus choosing the better of two; the first suits clear criteria, the second subjective ones.
- Watch for: describing only one.
### I2 | Name two biases of an LLM judge.
- Expect: two of positional, verbosity, self-enhancement.
- Watch for: naming hallucination instead.
### A1 | You use an LLM to grade 1,000 customer-service replies. How do you find out whether its grades can be trusted?
- Expect: have people grade a sample and compare; swap positions; use a clear rubric; use a different model from the one that wrote the replies.
- Watch for: asking the same model whether it is sure.
