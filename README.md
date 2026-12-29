# AI Job Interview Simulator (project version)

A mock interview for an entry-level business position involving AI. It runs in an AI agent on your own computer and tests the knowledge objectives of the course AI in Accounting and Business.

## Start an interview

1. Download this repository and open the folder as a project in an agent that reads `AGENTS.md`, such as Codex or Claude Code.
2. Open a new chat in the project and write **Start an interview**.
3. Answer one question at a time. There are six, from basic to difficult, in about five minutes.
4. Read the feedback: strengths, knowledge gaps, incorrect answers and what to review.

You can also name a topic: *Interview me about RAG*.

## How it works

| File | Role |
| --- | --- |
| `AGENTS.md` | Always loaded. Recognises a request for an interview and points to the skill. `CLAUDE.md` imports it for Claude Code. |
| `.agents/skills/ai-interview/SKILL.md` | The interview procedure: prepare, open, ask, give feedback, save. |
| `.agents/skills/ai-interview/references/feedback.md` | Loaded only at the end: how to assess answers. |
| `.agents/skills/ai-interview/scripts/pick_questions.py` | Draws the questions at random. |
| `knowledge/` | The knowledge base. |
| `transcripts/` | Finished interviews. |

Design choices:

- **Code draws the questions, the model conducts the interview.** A language model tends to pick the same popular topics. A script gives an even draw, always in order of difficulty, and avoids the topics of the last two interviews. Python is optional; without it the agent chooses.
- **Only the needed files are loaded.** The agent reads the files for the six drawn questions, not the whole knowledge base.
- **Every question has expected points and a common mistake.** The feedback is checked against the course material and not only against the model's own knowledge.
- **No feedback before the end.** This keeps it close to a real interview and to the oral exam.

## Knowledge base

The files are notes in original wording, written from the video transcripts with approximate times so that you can find the passage. The notes on the Anthropic course follow its written lessons. The full transcripts belong to their publishers and are not copied here. Where a video simplifies something, the note says so under "Beyond the video".

| Notes | Source |
| --- | --- |
| [01-llm-training-pipeline](knowledge/01-llm-training-pipeline.md) | Andrej Karpathy: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) |
| [02-llm-behaviour](knowledge/02-llm-behaviour.md) | Andrej Karpathy: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) |
| [03-reinforcement-learning](knowledge/03-reinforcement-learning.md) | Andrej Karpathy: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) |
| [04-ai-capabilities-and-limitations](knowledge/04-ai-capabilities-and-limitations.md) | Anthropic Academy: [AI Capabilities and Limitations](https://www.coursera.org/learn/ai-capabilities-and-limitations) |
| [05-how-llms-work](knowledge/05-how-llms-work.md) | IBM Technology: [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ) |
| [06-ai-ml-deep-learning-genai](knowledge/06-ai-ml-deep-learning-genai.md) | IBM Technology: [AI, Machine Learning, Deep Learning and Generative AI Explained](https://www.youtube.com/watch?v=qYNweeDHiyU) |
| [07-transformers](knowledge/07-transformers.md) | IBM Technology: [What are Transformers?](https://www.youtube.com/watch?v=ZXiruGOCn9s) |
| [08-context-window](knowledge/08-context-window.md) | IBM Technology: [What is a Context Window? Unlocking LLM Secrets](https://www.youtube.com/watch?v=-QVoIxEpFkM) |
| [09-hallucinations](knowledge/09-hallucinations.md) | IBM Technology: [Why Large Language Models Hallucinate](https://www.youtube.com/watch?v=cfqtFvWOfg0) |
| [10-rules-vs-agents](knowledge/10-rules-vs-agents.md) | IBM Technology: [AI Agents vs Business Rules: Which Should Make Decisions?](https://www.youtube.com/watch?v=i1ZmNUbRGD4) |
| [11-word-embeddings](knowledge/11-word-embeddings.md) | IBM Technology: [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4) |
| [12-vector-databases](knowledge/12-vector-databases.md) | IBM Technology: [What is a Vector Database?](https://www.youtube.com/watch?v=t9IDoenf-lo) |
| [13-rag](knowledge/13-rag.md) | IBM Technology: [What is Retrieval-Augmented Generation?](https://www.youtube.com/watch?v=T-D1OfcDW1M) |
| [14-prompt-vs-context-engineering](knowledge/14-prompt-vs-context-engineering.md) | IBM Technology: [Context Engineering vs. Prompt Engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8) |
| [15-tool-calling](knowledge/15-tool-calling.md) | IBM Technology: [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k) |
| [16-mcp-vs-api](knowledge/16-mcp-vs-api.md) | IBM Technology: [MCP vs API: Simplifying AI Agent Integration with External Data](https://www.youtube.com/watch?v=7j1t3UZA1TY) |
| [17-ai-agents](knowledge/17-ai-agents.md) | IBM Technology: [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI) |
| [18-agents-in-workflows](knowledge/18-agents-in-workflows.md) | IBM Technology: [Building AI Agents for Real-World Problems & Workflows](https://www.youtube.com/watch?v=4Vg2aVtrX8k) |
| [19-agent-skills](knowledge/19-agent-skills.md) | IBM Technology: [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q) |
| [20-agent-memory](knowledge/20-agent-memory.md) | IBM Technology: [The Four Types of Memory Every AI Agent Needs](https://www.youtube.com/watch?v=BacJ6sEhqMo) |
| [21-reasoning-models](knowledge/21-reasoning-models.md) | IBM Technology: [What Are Large Reasoning Models?](https://www.youtube.com/watch?v=enLbj0igyx4) |
| [22-ai-stack](knowledge/22-ai-stack.md) | IBM Technology: [What Is an AI Stack?](https://www.youtube.com/watch?v=RRKwmeyIc24) |
| [23-prompt-injection](knowledge/23-prompt-injection.md) | IBM Technology: [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA) |
| [24-benchmarks](knowledge/24-benchmarks.md) | IBM Technology: [What are Large Language Model Benchmarks?](https://www.youtube.com/watch?v=kDY4TodQwbg) |
| [25-llm-as-judge](knowledge/25-llm-as-judge.md) | IBM Technology: [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y) |
| [26-explainable-ai](knowledge/26-explainable-ai.md) | IBM Technology: [What is Explainable AI?](https://www.youtube.com/watch?v=jFHPEQi55Ko) |
| [27-synthetic-data](knowledge/27-synthetic-data.md) | IBM Technology: [What is Synthetic Data?](https://www.youtube.com/watch?v=HIusawrGBN4) |
| [28-selecting-use-cases](knowledge/28-selecting-use-cases.md) | IBM Technology: [Select the right AI use case for your business](https://www.youtube.com/watch?v=C1ecR-sIE1A) |
