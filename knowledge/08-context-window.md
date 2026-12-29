# Context windows
Source: IBM Technology, [What is a Context Window? Unlocking LLM Secrets](https://www.youtube.com/watch?v=-QVoIxEpFkM)

## Key ideas
- The context window is the model's working memory. It is measured in tokens. (0:00, 2:50)
- If a conversation becomes longer than the window, the earliest parts are no longer available and the model may guess, which can cause hallucinations. (1:50)
- The window holds more than the chat: model replies, the system prompt, attached documents, code and text retrieved through RAG all use space. (7:20)
- The video's rule of thumb is about 1.5 tokens per English word. Other sources give about 1.3. It depends on the tokenizer. (5:32)
- Larger windows have costs. Computation grows with the square of the length: twice the tokens needs about four times the processing. (9:00)
- Performance can fall. A 2023 paper found that models use information at the beginning or end of a long input better than information in the middle. (10:00)
- A longer input also gives attackers more room to hide harmful instructions. (10:20)

## Questions
### B1 | What is a context window?
- Expect: the maximum number of tokens that the model can take into account at once; its working memory.
- Watch for: confusing it with training data or permanent memory.
### B2 | What takes up space in a context window apart from the user's question?
- Expect: at least two of: system prompt, earlier messages, model replies, attached documents, retrieved text, tool results.
- Watch for: "only the current question".
### I1 | A long chat starts to ignore an instruction given at the beginning. What may have happened, and what would you do?
- Expect: the instruction fell outside the window or lost influence in a long input; repeat it, start a new chat or summarise.
- Watch for: "the model forgot because it was retrained".
### A1 | A colleague wants to paste 600 pages of reports into the prompt because the window is large enough. What would you say?
- Expect: it may fit, but cost and delay rise, material in the middle may be missed and hidden instructions are a risk; retrieve the relevant parts instead.
- Watch for: "a bigger window is always better".
