# NLP

**1. What are the common text preprocessing steps?**
"Usually cleaning the text, tokenizing and sometimes lowercasing, removing stopwords or lemmatizing. It depends on the model. For transformers I do very little, because their tokenizer handles most of it."

**2. Bag of Words vs TF-IDF vs embeddings?**
"Bag of Words just counts words. TF-IDF gives more weight to words that are important in one document but rare overall. Embeddings are dense vectors that capture meaning, so similar texts end up close together."

**3. What is Word2Vec?**
"It learns word vectors from context, so words used in similar ways get similar vectors. CBOW predicts a word from its neighbours, and Skip-gram does the reverse."

**4. Stemming vs lemmatization?**
"Stemming just cuts off endings, so it's fast but rough. Lemmatization returns the proper dictionary form, like 'better' to 'good' when it knows it's an adjective."

**5. What are NER and POS tagging?**
"NER finds names of people, places, organisations and so on. POS tagging labels each word as a noun, verb, adjective and so on."

**6. How did you approach ticket classification?**
"I converted the tickets into TF-IDF features and trained classical ML models to predict the category and intent. I compared them and picked the best one using F1 score. It was a simple, fast baseline that was easy to explain."

**7. What is tokenization in LLMs? (new)**
"The model breaks text into small pieces called tokens, often parts of words. This lets it handle rare or new words without needing a huge vocabulary."

**8. Static vs contextual embeddings? (new)**
"Word2Vec gives a word the same vector everywhere. BERT gives it a vector based on the sentence, so 'bank' in a river and 'bank' for money are different."

**9. When would you use classical ML instead of an LLM? (new)**
"If it's a clear classification task with labeled data, TF-IDF with a simple model is cheaper, faster and easier to debug. I'd move to a transformer or LLM if the baseline isn't good enough."
