# How large language models work
Source: IBM Technology, [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ)

## Key ideas
- An LLM is a foundation model applied to text and text-like content such as code. Foundation models are pre-trained on large amounts of unlabelled data and can be adapted to many tasks. (0:30)
- An LLM has three components: data, architecture and training. (2:30)
- GPT-3 has 175 billion parameters and was trained on 45 TB of data, according to the video. A parameter is a value that the model adjusts as it learns. (2:00)
- The architecture is a transformer, a neural network that relates each word to the others in the sequence. (2:53)
- Training: the model guesses the next word ("the sky is…"), compares the guess with the real text and adjusts its parameters to reduce the error. (3:20)
- Fine-tuning on a smaller, specific dataset makes a general model better at one task. (3:55)
- Business uses: customer-service chatbots, content creation, and generating or reviewing code. (4:23)

## Questions
### B1 | What are the three components of a large language model?
- Expect: data, architecture (a transformer) and training.
- Watch for: naming applications or hardware instead.
### B2 | What is a parameter in an LLM?
- Expect: a numerical value that the model adjusts during training; more parameters allow more complex patterns.
- Watch for: confusing parameters with training documents or with the user's settings.
### I1 | What is fine-tuning, and when could a company use it?
- Expect: extra training on a smaller, specialised dataset to improve one task, such as classifying support tickets in the company's own categories.
- Watch for: confusing it with writing a better prompt or with RAG.
### A1 | Give a business use of an LLM and explain which property of the technology makes it suitable and which makes it risky.
- Expect: a concrete use; the benefit of fluent, general language ability; a risk such as hallucination or varying output; a control such as human review.
- Watch for: benefits only.
