# How LLMs behave: hallucinations, memory, arithmetic and uneven ability
Source: Andrej Karpathy, [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI), 1:20–2:07

## Key ideas
- Hallucination has a training cause: example conversations answer "Who is X?" confidently, so the model copies that confident style even for a person it does not know. (1:20:32)
- Mitigation 1: test what the model knows by asking it factual questions several times, then add training examples in which the right answer to what it does not know is "I don't know". (1:25:00)
- Mitigation 2: let the model use tools such as web search. It emits a special token, generation pauses, the search runs, and the results are placed in the context window. (1:31:00)
- Knowledge in the parameters is a vague recollection, like something read a month ago. Information in the context window is working memory and can be used directly. Pasting the source text therefore gives better results than asking from memory. (1:38:00)
- A model has no lasting self. It starts fresh in each conversation. What it says about who built it comes from training data or a system prompt. (1:42:00)
- Each token gets a roughly fixed, small amount of computation. Hard problems must be spread over many tokens, so forcing an immediate answer makes mistakes more likely. (1:47:00)
- For arithmetic and counting, asking the model to use code is safer than its "mental arithmetic". (1:56:00)
- Models see tokens, not letters, which explains weak spelling and counting (for example the r's in "strawberry"). (2:01:11)
- Ability is uneven, like Swiss cheese: a model can solve Olympiad problems and still say that 9.11 is larger than 9.9. Use it as a tool, check the work and take responsibility for the result. (2:04:53, 3:08:00)

## Questions
### B1 | Why might an LLM fail to count the letters in a word?
- Expect: it processes tokens, not individual letters; counting is also a weak skill; using code solves it.
- Watch for: "it does not know how the word is spelled".
### B2 | What is the difference between what a model knows from training and what is in its context window?
- Expect: training knowledge is a vague recollection in the parameters; the context window is working memory that the model can read directly.
- Watch for: saying that the chat updates the parameters.
### I1 | You need an LLM to summarise a contract. Is it better to name the contract or paste its text, and why?
- Expect: paste it, because the text is then in the context window and need not be recalled or guessed.
- Watch for: assuming that a well-known document will be remembered exactly.
### I2 | Why does asking a model to give only the final number make a calculation less reliable?
- Expect: computation per token is limited; intermediate steps spread the work over tokens; code is safer still.
- Watch for: "the steps are only there for the reader".
### A1 | Why does an LLM often sound confident when it is wrong, and how do developers reduce the problem?
- Expect: it imitates confident training answers; developers probe what it knows and train it to say "I don't know"; they also give it search or other tools.
- Watch for: "it is lying", or claiming that the problem is fully solved.
### A2 | A model solves a hard valuation problem correctly and then makes a simple comparison error. What does this tell a manager about using it?
- Expect: ability is uneven, so success on hard tasks does not guarantee easy ones; check outputs, use code for numbers, keep a responsible person.
- Watch for: concluding that easy tasks need no review.
