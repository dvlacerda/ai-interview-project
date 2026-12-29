# Transformers
Source: IBM Technology, [What are Transformers?](https://www.youtube.com/watch?v=ZXiruGOCn9s)

## Key ideas
- A transformer turns one sequence into another, for example an English sentence into French. (1:04)
- The original design has an encoder, which works on the input, and a decoder, which produces the output. (1:50)
- The attention mechanism gives each item context from the rest of the sequence, whatever its position. (3:50)
- Unlike recurrent neural networks (RNNs), transformers need not process the sequence in order. They can work in parallel, which makes training much faster. (4:21)
- The video calls them semi-supervised: pre-trained on unlabelled data, then fine-tuned with labelled data. (3:17)
- Uses: translation, summarising, writing, and also chess and image processing. (4:45)
- Beyond the video: GPT models use only the decoder part of the original design.

## Questions
### B1 | What is a transformer, and what does the T in GPT stand for?
- Expect: a neural-network architecture for sequences that uses attention; GPT means generative pre-trained transformer.
- Watch for: "transformers only translate".
### I1 | What does the attention mechanism do?
- Expect: it weighs how relevant the other parts of the sequence are to each token, which gives the token its meaning in context.
- Watch for: "it makes the model focus on the first word".
### I2 | Why did transformers replace recurrent neural networks for language?
- Expect: RNNs process in order; transformers process in parallel, which speeds up training, and attention connects distant words.
- Watch for: "transformers use less data".
### A1 | Take the sentence "The bank raised its rate because it feared inflation." How does attention help the model with "bank" and "it"?
- Expect: it links "bank" to words such as "rate" and "inflation" (a financial institution, not a riverbank) and "it" to "bank".
- Watch for: claiming that the model looks up a dictionary.
