# LLMs, GenAI and RAG (MOST IMPORTANT)

**1. What is an LLM?**
Large transformer trained on huge text to predict the next token. Can be prompted for many tasks without retraining.

**2. Tokens, context window?**
Token = piece of text (word/subword). Context window = max tokens model can see (prompt + response). Long docs need chunking/RAG.

**3. Temperature, top-p, top-k?**
Temperature controls randomness (low = deterministic, high = creative). Top-p/top-k limit sampling to likely tokens.

**4. What is hallucination? How to reduce?**
Model confidently generates false info. Reduce with RAG (grounding), "answer only from context" prompts, lower temperature, citations, validation, evaluation.

**5. Prompt engineering techniques?**
Clear instructions, role, few-shot examples, chain-of-thought, structured output (JSON), delimiters, constraints.

**6. Zero-shot vs few-shot?** Zero: no examples. Few: give examples in prompt.

**7. What is RAG and why use it?**
Retrieval-Augmented Generation: retrieve relevant chunks from your data, add to prompt, then LLM answers. Gives up-to-date/private knowledge, reduces hallucination, no retraining needed, cheaper than fine-tuning.

**8. Explain RAG pipeline end-to-end.** (SAY THIS CONFIDENTLY)
Indexing: Load docs -> split into chunks -> create embeddings -> store in vector DB.
Query time: embed question -> similarity search top-k chunks -> put into prompt with question -> LLM generates answer (with sources).

**9. RAG vs fine-tuning?**
RAG: add knowledge, changes often, needs citations, cheap. Fine-tuning: change behavior/style/format or domain skill, not ideal for fast-changing facts. Often combined.

**10. Chunking strategies?**
Fixed-size (character/token), recursive, semantic. Chunk size/overlap trade-off: too small loses context, too large adds noise and cost. Overlap keeps continuity.

**11. What are embeddings?**
Vectors representing meaning; similar texts are close in vector space. Measured via cosine similarity.

**12. Vector database?**
Stores embeddings and does fast approximate nearest-neighbor search. FAISS, Chroma, Pinecone, Qdrant, Weaviate. (Mention the one you used.)

**13. Retrieval techniques?**
Similarity search, **MMR** (balances relevance and diversity), **multi-query** (LLM rewrites query several ways), hybrid search (BM25 + vector), reranking.

**14. How to improve RAG quality?**
Better chunking, metadata filtering, hybrid search, reranker, query rewriting, tuned top-k, better prompts, evaluate with test questions. Check retrieval first before blaming the LLM.

**15. How do you evaluate RAG?**
Retrieval: hit rate/recall@k, MRR. Generation: faithfulness (grounded?), answer relevance, context precision. Tools: RAGAS, manual test set (you have `demo_questions.md` and `test_results.md` in Aether, mention them!).

**16. Cosine similarity vs dot product vs Euclidean?** Cosine measures angle (direction), ignores magnitude, most common for text embeddings.

**17. What is LoRA / PEFT?** Fine-tune a few small added low-rank matrices instead of all weights, saving memory/compute.

**18. What is quantization?** Reduce weight precision (FP16 -> INT8/4) to cut memory and speed up inference with small quality loss.

**19. Open-source vs API models?** API (OpenAI, Gemini): easy, strong, costs/privacy concerns. Open-source (Llama, Qwen via Ollama/HuggingFace): control, privacy, cost at scale, but needs infra.

**20. Structured output?** Force the LLM to return JSON/Pydantic schema so downstream code is reliable (you used Pydantic).

**21. Guardrails / prompt injection?** Validate inputs/outputs, restrict tools, separate system and user content, don't trust retrieved text blindly.
