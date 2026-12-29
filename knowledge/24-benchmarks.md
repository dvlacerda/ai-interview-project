# LLM benchmarks
Source: IBM Technology, [What are Large Language Model Benchmarks?](https://www.youtube.com/watch?v=kDY4TodQwbg)

## Key ideas
- A benchmark is a standard test: set tasks, a metric and a score, used to compare models. (0:00)
- Steps: prepare sample data, test the model (zero-shot, few-shot or fine-tuned), score the result. (0:50)
- Metrics: accuracy (share of correct answers), recall (how many of the true positives are found) and perplexity (how well the model predicts text; lower is better). (1:50)
- Limitations: may miss unusual cases, a model may overfit to the test, and a benchmark stops being useful once models reach the top score. (5:17)
- Beyond the video: recall is a share, true positives divided by all actual positives. Test questions may also have been in the training data (contamination).

## Questions
### B1 | What is an LLM benchmark used for?
- Expect: comparing models on the same tasks with the same metric.
- Watch for: "it proves which model is best for everything".
### I1 | Name two limitations of benchmarks.
- Expect: two of: miss edge cases, overfitting or contamination, saturation, not representative of the company's task.
- Watch for: "they are expensive" as the only point.
### A1 | A vendor says its model scores 92% on a well-known benchmark. How would you decide whether it suits your accounting task?
- Expect: ask what the test measures; test on your own representative examples with known answers; compare error types, cost and consistency.
- Watch for: accepting 92% as the expected accuracy on your task.
