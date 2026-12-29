# Synthetic data
Source: IBM Technology, [What is Synthetic Data?](https://www.youtube.com/watch?v=HIusawrGBN4)

## Key ideas
- Synthetic data is generated artificially to copy the properties of real data. It does not come from real events. (0:30, 1:20)
- Reasons: real data can be scarce or confidential, such as financial or medical records. Synthetic data is cheap and can be labelled perfectly. (2:00)
- Uses: training models, testing fraud detection, simulating roads for self-driving cars, reducing bias. (3:13)
- Limits: it cannot capture every real-world factor or unexpected event. Leicester City's league win at odds of 5,000 to 1 is the example. (4:16)
- Methods: change existing data (add noise, transform it), generative adversarial networks (GANs), or statistical generators. (5:00)
- Beyond the video: synthetic data can copy bias from its source, and can still reveal information about real people if made carelessly.

## Questions
### B1 | What is synthetic data, and why would a company use it?
- Expect: artificial data that imitates real data; useful when real data is scarce, costly or confidential.
- Watch for: "it is just false data and has no use".
### I1 | Name one benefit and one limitation of synthetic data for fraud detection.
- Expect: can create many labelled examples of rare fraud; may miss new fraud patterns.
- Watch for: claiming that it fully replaces real data.
### A1 | A model trained only on synthetic invoices scores 99% in testing. Would you put it to use?
- Expect: not yet; test it on real invoices, look for unrepresented cases and copied bias, and start with human review.
- Watch for: accepting a score measured on synthetic data.
