# Explainable AI
Source: IBM Technology, [What is Explainable AI?](https://www.youtube.com/watch?v=jFHPEQi55Ko)

## Key ideas
- Many AI models are black boxes: even their makers cannot fully explain a specific result. Explainable AI (XAI) helps people understand and trust results. (1:07)
- Three methods: prediction accuracy, traceability and decision understanding. The first two are technical; the third concerns people. (2:14)
- LIME explains individual predictions of a classifier. DeepLIFT compares each neuron's activation with a reference. (3:00, 3:19)
- A dashboard can show which factors drove a decision and the smallest change that would alter it. (4:10)
- XAI also helps to monitor fairness, quality and drift, which is a loss of performance when real data comes to differ from training data. (4:50)
- It supports regulation and lets affected people challenge a decision. Uses include finance, health care and criminal justice. (5:40, 6:33)

## Questions
### B1 | What is a black box in AI, and why is it a problem in business?
- Expect: a model whose reasoning cannot be seen; hard to trust, audit or challenge.
- Watch for: confusing it with secret or proprietary software.
### I1 | What is model drift?
- Expect: performance declines over time because real data changes from the training data.
- Watch for: "the model changes its own parameters".
### A1 | A bank's model rejects a loan. What should an explanation contain for the customer, and what for the auditor?
- Expect: customer: main factors and what would change the outcome; auditor: data, method, consistency, tests for bias and drift.
- Watch for: "the algorithm decided" as an explanation.
