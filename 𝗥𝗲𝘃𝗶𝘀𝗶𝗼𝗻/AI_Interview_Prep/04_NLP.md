# NLP

**1. Text preprocessing steps?** Lowercase, remove punctuation/stopwords, tokenization, stemming/lemmatization.
**2. BoW vs TF-IDF vs embeddings?** BoW counts words; TF-IDF weights rare-but-important words; embeddings (Word2Vec, BERT) capture meaning in dense vectors.
**3. Word2Vec?** Learns vectors so similar-context words are close (CBOW, Skip-gram).
**4. Stemming vs lemmatization?** Stemming chops suffixes (fast, crude); lemmatization gives dictionary base word (accurate).
**5. NER, POS tagging?** Named entity recognition finds entities; POS tags grammatical role.
**6. How did you do ticket classification?** TF-IDF + classical ML (no DL), predicted category and intent, compared models, picked best by F1.
