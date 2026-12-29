# Retrieval-augmented generation (RAG)
Source: IBM Technology, [What is Retrieval-Augmented Generation?](https://www.youtube.com/watch?v=T-D1OfcDW1M)

## Key ideas
- RAG addresses two LLM problems: answers without a source and answers that are out of date. (1:06)
- The system first retrieves relevant content from a content store, which can be open (the internet) or closed (company documents), and then generates the answer. (2:50)
- The prompt then has three parts: the instruction, the retrieved content and the user's question. (4:10)
- To update knowledge, change the content store. The model need not be retrained. (4:30)
- The answer can point to evidence, and the model can say "I don't know" when the store has no answer. (5:10)
- Weak point: if the retriever finds poor material, a question that could have been answered may not be. (5:40)
- The example is the planet with the most moons: Jupiter from memory (88), Saturn after checking (146 in the video). The number keeps changing, which is the point. (1:40)

## Questions
### B1 | What does RAG stand for, and what problem does it solve?
- Expect: retrieval-augmented generation; it supplies current, sourced information to a model whose training knowledge is limited and dated.
- Watch for: "it retrains the model on your documents".
### I1 | Describe the steps from a user's question to the answer in a RAG system.
- Expect: question → search the content store → add the retrieved text to the prompt → the model answers, ideally with sources.
- Watch for: leaving out the retrieval step.
### I2 | A company's travel policy changes every quarter. Why is RAG a better choice than fine-tuning?
- Expect: only the document needs updating; no retraining; the answer can cite the policy.
- Watch for: "fine-tuning cannot include company information".
### A1 | A RAG assistant gives a wrong answer although the right document is in the store. Where could it have gone wrong?
- Expect: the retriever found the wrong passage; the document was split badly; the model ignored or misread the text; an outdated version was also stored.
- Watch for: assuming that RAG rules out hallucination.
