# LLMs, GenAI and RAG (MOST IMPORTANT)

**1. What is an LLM?**
"It's a large neural network, usually a transformer, trained on a huge amount of text to predict the next token. Because it learns so much about language this way, we can use it for many tasks just by prompting it."

**2. What are tokens and the context window?**
"A token is a small piece of text, like a word or part of a word. The context window is how many tokens the model can handle at once, including input and output. So for long documents, we usually retrieve only the relevant parts."

**3. What do temperature, top-p and top-k do?**
"They control how the next token is picked. Low temperature gives more predictable answers and high temperature more variety. Top-k keeps only the k most likely tokens, and top-p keeps the smallest set whose probabilities add up to p."

**4. What is hallucination, and how do you reduce it?**
"It's when the model says something false with full confidence. To reduce it, I ground answers with RAG, tell the model to say it doesn't know when the context has no answer, show sources and test with real questions. We can reduce it, but we can't fully remove it."

**5. Which prompting techniques do you use?**
"I give clear instructions and context, add a few examples when needed, use delimiters and ask for a specific output format. Then I test the prompt on different inputs, including awkward ones."

**6. Zero-shot vs few-shot?**
"Zero-shot means we just give the instruction. Few-shot means we also show a few examples, which helps when we need a particular format or style."

**7. What is RAG, and why use it?**
"RAG stands for Retrieval-Augmented Generation. Before the model answers, we search our own data for relevant pieces and add them to the prompt. So it can use private or recent information without retraining."

**8. Walk me through a RAG pipeline.** (Practice this a lot)
"There are two stages. First is indexing: we load the documents, split them into chunks, create embeddings and store them in a vector database. Second is query time: we embed the question, find the most similar chunks, put them in the prompt with the question, and the LLM writes an answer, ideally with sources."

**9. RAG vs fine-tuning?**
"I'd use RAG when the model needs knowledge, especially knowledge that changes or needs citations. I'd use fine-tuning when I want to change behaviour, like tone or output format. Sometimes it makes sense to combine them."

**10. How do you choose chunk size?**
"It's a trade-off. Very small chunks lose context, and very large ones add noise and cost. I usually start with recursive splitting and some overlap, then adjust based on test questions."

**11. What are embeddings?**
"They're vectors that represent meaning. Texts with similar meaning are close together, so we can search by meaning and not just exact words."

**12. What is a vector database?**
"It stores embeddings and quickly finds the closest ones, usually using approximate search. Examples are Chroma, Qdrant and Pinecone. FAISS is a library that does the similarity search part. In my project I used [name], because [reason]."

**13. Which retrieval techniques do you know?**
"Basic similarity search, MMR to get relevant but varied results, multi-query where the LLM rephrases the question, hybrid search that mixes keyword and vector search, and reranking to reorder the top results."

**14. Your RAG answers are poor. What do you do?**
"First I check the retrieved chunks. If the right information isn't there, the problem is retrieval, so I look at chunking, top-k, hybrid search or reranking. If the information is there but the answer is wrong, I work on the prompt or try a better model."

**15. How do you evaluate a RAG system?**
"I check retrieval and generation separately. For retrieval, recall at k or hit rate. For answers, faithfulness and relevance. I keep a set of test questions with expected answers, and a tool like RAGAS can help."

**16. Cosine similarity vs dot product vs Euclidean distance?**
"Cosine looks at the angle between vectors and ignores length. Dot product is affected by length too. Euclidean measures straight-line distance. For normalized embeddings, all three give the same ranking."

**17. What is LoRA?**
"It's an efficient way to fine-tune. We keep the original weights frozen and train small low-rank matrices, so it needs much less memory."

**18. What is quantization?**
"It means storing weights in lower precision, like 8-bit or 4-bit. The model uses less memory and can run faster, with some possible loss in quality."

**19. API model or open-source model?**
"APIs are quick to start with and you don't manage any hardware. Open-source models give more control and privacy, but you have to host them. I'd decide based on data sensitivity, budget, traffic and quality needs."

**20. Why is structured output useful?**
"Code needs predictable data. So we ask the model to follow a JSON or Pydantic schema, validate the result and retry or handle the error if it fails."

**21. What is prompt injection?**
"It's when text from a user or a document tries to override the system's instructions. I'd treat retrieved content as untrusted, limit what tools can do, validate inputs and outputs and ask for human approval for risky actions."

**22. How would you reduce cost and latency? (new)**
"I'd shorten the context, cache repeated queries, use a smaller model for simple tasks and stream the response so it feels faster."

**23. How would you handle a 500-page PDF? (new)**
"I wouldn't send it all to the model. I'd index it in chunks with page metadata, in batches, and retrieve only what's needed. For a full summary, I'd summarise section by section and then combine."

**24. What is a reranker? (new)**
"It's a second model that scores each retrieved chunk against the question more carefully. It's slower, so we only run it on the top candidates."

**25. What happens if nothing relevant is retrieved? (new)**
"The system should say it couldn't find the answer, not guess. I can use a relevance threshold and a clear fallback message."
