# Vector databases
Source: IBM Technology, [What is a Vector Database?](https://www.youtube.com/watch?v=t9IDoenf-lo)

## Key ideas
- A vector database stores data such as text, images and audio as numerical vectors and finds items that are similar. (1:20)
- It follows earlier database types: SQL for structured tables, NoSQL for documents, graph databases for relationships. (0:20)
- Uses: memory and knowledge for chatbots, image, video and voice recognition, similarity search and recommendations. (3:08)
- Benefits: accepts many kinds of unstructured data, scales to millions or billions of vectors, and answers queries quickly because the data is numerical and indexed. (5:18)
- Companies can combine several database types; a vector database does not replace the others. (7:23)

## Questions
### B1 | What does a vector database store, and what is it good at?
- Expect: embeddings (vectors) of text, images or audio; finding similar items quickly.
- Watch for: "it stores tables of numbers like a spreadsheet".
### I1 | How does a search in a vector database differ from a SQL query?
- Expect: SQL matches exact conditions on structured fields; vector search ranks items by similarity of meaning.
- Watch for: "vector databases are just faster SQL".
### A1 | A company stores invoices in a SQL database and wants an assistant that also answers questions about supplier contracts. Would you move everything to a vector database?
- Expect: no; keep amounts and dates in SQL for exact queries; use vectors for contract text; combine both.
- Watch for: using similarity search to add up invoice amounts.
