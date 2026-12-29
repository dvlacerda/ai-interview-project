# How an LLM is trained: pre-training, tokens and the base model
Source: Andrej Karpathy, [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI), 0:00–1:20

## Key ideas
- Three training stages: pre-training (knowledge), supervised fine-tuning (assistant behaviour), reinforcement learning (practice at solving problems). The analogy is a textbook: reading the chapters, studying worked examples, doing the exercises. (3:07:00)
- Pre-training data is filtered web text. FineWeb, the example used, ends at about 40 TB of text and 15 trillion tokens after steps such as text extraction, language filtering, de-duplication and removal of personal data. (4:30, 32:30)
- Tokenization turns text into IDs from a fixed vocabulary. Byte-pair encoding merges frequent neighbouring symbols, trading a larger vocabulary for shorter sequences. GPT-4 has 100,277 possible tokens. (10:30)
- Training adjusts billions of parameters, which start random, so that the predicted probabilities for the next token match the patterns in the training text. (21:00)
- Inference means generating: the network gives a probability for every possible next token, one is sampled, it is added to the sequence, and the process repeats. Parameters do not change. Sampling is why the same prompt can give different answers. (26:01)
- A base model is an "internet document simulator". It continues text; it does not yet behave as an assistant. Its parameters are like a lossy compression of the internet, so frequent facts are recalled better than rare ones. (48:00)
- Scale comparison: GPT-2 (2019) had about 1.6 billion parameters, 1,024 tokens of context and about 100 billion training tokens. Llama 3.1's largest base model has 405 billion parameters and 15 trillion training tokens. (31:30, 45:40)
- Reproducing GPT-2 fell from an estimated $40,000 in 2019 to about $600, because of better data, hardware and software. (33:30)
- Supervised fine-tuning continues training on conversations written or edited by people who follow labelling instructions (helpful, truthful, harmless). It is far cheaper than pre-training. The assistant can be thought of as a statistical simulation of such a labeller. (59:23, 1:10:00)

## Questions
### B1 | What does a large language model actually do when it writes an answer?
- Expect: predicts a probability for each possible next token; one token is chosen; it is appended and the step repeats.
- Watch for: saying that it looks up a stored answer in a database, or that it plans the full text first.
### B2 | What is a token, and why do models use tokens instead of whole words or single letters?
- Expect: a chunk of text from a fixed vocabulary, often part of a word; tokens balance vocabulary size against sequence length.
- Watch for: "a token is always one word".
### I1 | What is the difference between a base model and an assistant such as ChatGPT?
- Expect: the base model comes from pre-training and continues documents; the assistant has also been fine-tuned on example conversations, which gives it the question-and-answer behaviour.
- Watch for: saying that the difference is only size, or that the assistant was programmed with explicit rules.
### I2 | Why can the same prompt give two different answers?
- Expect: the output is sampled from a probability distribution, and one different token changes what follows.
- Watch for: saying the model learned something between the two attempts.
### A1 | Karpathy describes a model's parameters as a lossy compression of the internet. What does that mean for a company that relies on a model's memory for facts?
- Expect: knowledge is approximate; rare or company-specific facts are unreliable; there is a cut-off date; give the model the document or a search tool and verify the result.
- Watch for: "the model stores the web pages exactly".
### A2 | When you ask an assistant for "the top five" of something, who or what are you really getting an answer from?
- Expect: a statistical imitation of the skilled human labellers whose examples were used in fine-tuning, combined with pre-training knowledge; it did no fresh research unless it used a tool.
- Watch for: "an objective ranking it calculated".
