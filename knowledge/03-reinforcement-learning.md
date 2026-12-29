# Reinforcement learning, RLHF and thinking models
Source: Andrej Karpathy, [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI), 2:07–3:15

## Key ideas
- In reinforcement learning (RL) the model tries many solutions to a problem. Solutions that reach the correct answer are reinforced. (2:14:42)
- RL is needed because what is easy for a human is not what is easy for a model, so human labellers cannot know which solution steps suit it best. (2:16:00)
- DeepSeek-R1 was an important public paper on this stage. As accuracy rose, answers became longer: the model learned to re-check, backtrack and try other approaches. Nobody coded this; it emerged from training. (2:27:47)
- AlphaGo shows the potential. A model that imitates experts levels off near expert level, while RL went beyond the best human players. Move 37 was one that a human would have played with a probability of about 1 in 10,000. (2:42:07)
- Verifiable domains (maths, code) have answers that can be checked automatically. Unverifiable domains (jokes, summaries, poems) do not. (2:48:26)
- RLHF (reinforcement learning from human feedback) handles unverifiable domains. People rank a limited number of outputs, a reward model learns to imitate those rankings, and the LLM is trained against the reward model. (2:50:00)
- Advantage of RLHF: ranking is easier for people than writing an ideal answer. Weakness: the reward model is only an imitation of human judgement, and RL eventually finds nonsense that scores highly. Training must be stopped early. (2:58:00, 3:01:00)
- Expected next steps: multimodal models, agents that work for longer under supervision, and computer use. After deployment the parameters are fixed; the model adapts only through its context window. (3:09:39)

## Questions
### B1 | In simple terms, how does a model learn through reinforcement learning?
- Expect: trial and error; many attempts; the ones that lead to a good result are made more likely.
- Watch for: describing it as copying human examples, which is supervised fine-tuning.
### I1 | How does supervised fine-tuning differ from reinforcement learning?
- Expect: fine-tuning imitates example answers; RL lets the model practise and discover what works from a reward.
- Watch for: treating the two as the same.
### I2 | What does RLHF stand for, and what is the reward model's role?
- Expect: reinforcement learning from human feedback; the reward model learns human preferences from rankings and scores outputs so that people do not have to score every one.
- Watch for: saying that people rate each training output.
### A1 | Why can RLHF not be run indefinitely, while RL on maths problems can go on much longer?
- Expect: the reward model is an imperfect simulation that can be gamed; a maths answer is simply right or wrong and hard to game.
- Watch for: blaming cost only.
### A2 | What does AlphaGo's move 37 suggest about reasoning models?
- Expect: RL can discover strategies that people would not use, so models need not be limited to imitation; for open-ended thinking this is still early, and whether it transfers to unverifiable tasks is an open question.
- Watch for: claiming that LLMs already exceed people in every domain.
