# Word embeddings
Source: IBM Technology, [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4)

## Key ideas
- An embedding represents a word as a vector of numbers. Words with related meanings are placed close together. (0:00)
- Machine-learning algorithms need numbers as input, not raw text. (0:30)
- Uses: spam detection and topic classification, recognising names and places, similarity and analogies (king is to queen as man is to woman), and finding related documents. (1:06)
- Real embeddings have hundreds of dimensions. (3:40)
- Frequency-based methods such as TF-IDF give weight to words that are common in one document but rare elsewhere. (4:12)
- Prediction-based methods learn from context. Word2vec (Google, 2013) has two forms: CBOW predicts a word from its context, skip-gram predicts the context from a word. GloVe (Stanford, 2014) uses how often words occur together in the whole corpus. (5:14, 6:17)
- Traditional embeddings give each word one fixed vector. Transformers give contextual embeddings: "bank" differs between money and river. (7:25)
- Beyond the video: opposites such as happy and sad often lie close together in real embeddings, because they appear in similar contexts.

## Questions
### B1 | What is a word embedding, and why is it needed?
- Expect: a numerical vector that captures meaning; models process numbers, and similar meanings lie close together.
- Watch for: "a code number for each word", which says nothing about meaning.
### I1 | How could embeddings help a company search its internal documents?
- Expect: search by meaning, so "travel costs" finds a text on "trip expenses" even without shared words.
- Watch for: describing ordinary keyword search.
### A1 | How does a contextual embedding differ from a word2vec embedding?
- Expect: word2vec gives one fixed vector per word; a transformer's vector depends on the sentence, with an example such as "bank".
- Watch for: "contextual embeddings simply have more dimensions".
