# AI Capabilities and Limitations (Anthropic Academy)
Source: Anthropic Academy, [AI Capabilities and Limitations](https://www.coursera.org/learn/ai-capabilities-and-limitations)

These notes follow the written lessons of the course. Lesson names replace times.

## Key ideas
- Generative AI produces new content. Most AI in daily use, such as spam filters and fraud detection, sorts or predicts instead. (What We Mean by AI)
- Generative AI has four properties: next token prediction, knowledge, working memory and steerability. Each is a continuum on which the same mechanism causes both the strength and the weakness. (What We Mean by AI)
- Calibrated trust means judging where a specific task lies on each continuum, not trusting or distrusting AI in general. (What We Mean by AI)
- Pre-training produces a model that completes documents. Fine-tuning adds assistant behaviour, and the human judgements used in it leave traces: agreeing too easily (sycophancy), long answers, too much caution, and confidence that does not match reliability. (How AI Gets Its Character)
- Next token prediction: strong on familiar patterns such as summarising; weak where "true" must be told from "sounds true". Invention concentrates in specifics: names, dates, statistics, citations, URLs and quotes. (Next Token Prediction)
- Knowledge: comes from training data and stops at a cut-off date. Strong on frequent, consistent topics; weak on rare, recent, local or disputed ones. Typical failures are outdated facts, uneven coverage, inherited bias and not knowing where a fact came from. Search, RAG and tools fill the gaps. (Knowledge)
- Working memory: the context window has a fixed size. It fails suddenly, like a cliff, sometimes without warning. The model does not learn from corrections between conversations. Put important material first, divide long work, and supply the context again. (Working Memory)
- Steerability: the model follows instructions by continuing a pattern. Control is good for short, concrete, checkable instructions and weaker for long reasoning, vague requests and exact calculation. Typical failures are reasoning drift, where small errors build up, and following the letter but not the intention. State the goal as well as the format, and add checkpoints. (Steerability)
- Most real failures combine two properties. Invented citations: next token prediction with knowledge. Drift in a long chat: working memory with steerability. Naming the pair points to the fix. (When Properties Collide)
- The course accompanies the 4D Framework of human skills: delegation, description, discernment and diligence. The limits of AI will move, but the four properties stay useful. (Intro, Next Steps)

## Questions
### B1 | Which four properties of generative AI explain both what it does well and where it fails?
- Expect: next token prediction, knowledge, working memory, steerability.
- Watch for: naming the four human skills (delegation, description, discernment, diligence) instead.
### B2 | How does generative AI differ from the AI in a spam filter?
- Expect: generative AI creates new content; a spam filter classifies existing content.
- Watch for: "a spam filter is not AI".
### I1 | In which parts of an AI-written text are invented facts most likely, and why?
- Expect: in specifics such as names, dates, figures, citations and links; the model writes what sounds likely and does not check whether it is true.
- Watch for: "in the general explanations".
### I2 | What is sycophancy in an AI assistant, and how can you reduce it?
- Expect: it agrees too easily with the user; a trace of fine-tuning on human judgements; ask openly for criticism and avoid leading questions.
- Watch for: "the AI is being polite on purpose".
### I3 | You tell an AI to "make this report shorter" and the result is shorter but useless. What went wrong?
- Expect: it followed the words but not the intention; state the goal and the reader, not only the format.
- Watch for: repeating the same instruction more forcefully.
### A1 | An AI-written market report contains a citation that does not exist. Which properties are involved, and what is the right fix?
- Expect: next token prediction and knowledge; verify specifics, and use search or supplied sources.
- Watch for: a vague "AI is unreliable" without a targeted fix.
### A2 | After fifty messages an assistant no longer follows the rules you set at the start. Diagnose the problem and suggest a fix.
- Expect: working memory with steerability; restate the rules, start a new chat with a summary, or keep them in standing instructions.
- Watch for: "the model has learned bad habits from the chat".
### A3 | What does calibrated trust in AI mean for a finance team?
- Expect: trust depends on the task; for example light checks for summarising a supplied text, strict checks for figures, citations and recent rules.
- Watch for: one rule for all tasks.
