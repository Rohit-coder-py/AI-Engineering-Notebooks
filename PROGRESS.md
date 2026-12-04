# PROGRESS.md
### or: *How I Learned to Stop Worrying and Version-Control My Brain*

**Rohit Jha** — 17 — BCA, first semester — somewhere between "beginner" and "dangerous."

---

## Before we begin: a disclaimer about this document

This is a progress file. It is aware that it is a progress file. It knows that "progress" is a suspicious word — a straight line drawn after the fact over something that was actually a pile of tabs, half-finished notebooks, and one very long night involving a shape mismatch.

I have been told that people ask, *"What have you covered till date?"* — a question that assumes knowledge is a list of things you can tick off. It is not, entirely. But a list is what was requested, and a list is a useful fiction, so here is mine. Read it as an inventory, not a certificate.

I am 17. I am in my first semester of BCA. Everything below happened in less than a year, which either says something about me or about how fast the internet lets you learn things. Possibly both.

---

## May

In May, I started with Python.

Not because of a grand plan. Because someone said Python is where you start, and I had a laptop and an unreasonable amount of free time. I learned that `print("hello")` works, that indentation is not decorative, and that a variable is not a box but a name attached to an object that may or may not want to be attached to it.

Then it kept going. It did not stop in May, which is the only part of the story that matters.

---

## The order in which things happened (approximately)

May → December. Seven months, or six, depending on whether you count May itself — which I do, because I am an optimist.

- **May:** Python. The basics. The humbling.
- **Then:** the mathematics I had previously avoided on principle — linear algebra, calculus, probability.
- **Then:** data analysis — NumPy, Pandas, and the strange joy of making a chart that is *correct*.
- **Then:** machine learning — where models are trained, evaluated, and quietly embarrassed by their test set.
- **Then:** deep learning — neural networks, PyTorch, and the discovery that "it works" and "I know why it works" are different achievements.
- **Then:** NLP — words turned into numbers, and numbers turned back into meaning, approximately.
- **Then:** SQL and databases — because data has to live somewhere, and it refuses to live in my Downloads folder forever.
- **Then:** Generative AI — LLMs, RAG, agents, LangGraph, FastAPI, Docker. The part where the pieces start talking to each other.
- **Now:** Month 6. Capstones. Fewer things, bigger things. 🔄

The order is a lie of convenience. Nothing happened in a straight line. I went back constantly. That is the actual method.

---

## What I've actually covered

### 🐍 Python — the foundation, revised twice
Variables and assignment · dynamic typing · references and object identity · data types · type conversion · operators · `set` vs `frozenset` · hashability · complex numbers · conditionals · loops · `break`/`continue`/`pass` · lists · tuples · sets · dictionaries · functions (arguments, scope, LEGB, functional tools, design) · strings (fundamentals, methods, advanced) · comprehensions · file and error handling · modules · interview questions for Days 1–3.

### 📊 Data Analysis & Visualisation
**NumPy** (arrays, broadcasting, statistics, array manipulation, plus a revision notebook and 50 interview questions) · **Pandas** (Series, DataFrame, filtering, groupby, missing values) · **Matplotlib** · **Seaborn** (distribution, categorical, matrix, regression) · **Plotly & Cufflinks** · **EDA** (workflow, correlation, outliers).

### 🧮 Mathematics for AI
**Linear algebra** — straight lines, coordinate geometry, vectors, matrices, determinants, eigenvalues and eigenvectors. **Calculus** — functions, limits, differentiation and its applications, integration. **Statistics & probability** — descriptive statistics, distributions, the basics of chance. Plus handwritten notes, because typing equations is a punishment.

### 🗃️ SQL & DSA
**SQL** — CRUD, clauses and operators, joins, relationship types, string and aggregate functions, data types, ALTER, views, procedures. **DSA** — time complexity, arrays, singly linked lists. The beginning of a much longer conversation.

### 🤖 Machine Learning
Supervised vs unsupervised · regression and classification (Linear/Logistic, KNN, SVM, trees, K-Means) · train/test split · cross-validation · encoding · feature scaling · hyperparameter tuning · model evaluation · training multiple models · saving and loading models.

### 🧠 Deep Learning
Perceptron, ANN, forward propagation · activation and loss functions · optimizers · designing architectures in PyTorch · CNNs, pooling, transfer learning (EfficientNet, ResNet, MobileNet) · RNN, LSTM, GRU · transformers and attention · loading saved models · the habits that separate a notebook from a project.

### 💬 NLP
The pipeline · text preprocessing · Bag-of-Words and TF-IDF · Word2Vec · text classification · POS tagging · NLP with machine learning and with deep learning.

### 🖥️ Streamlit
Chapter-wise fundamentals · sidebar · `st.session_state` · text and file handling · PDF handling · four different UI design attempts, one of which I would show people.

### 🤖 Generative AI & LLMs — the month that changed the shape of the work
**LLM foundations** — hosted models (Groq), Hugging Face inference, running models locally, tokens and sampling, prompt templates, embeddings, structured output.
**RAG** — document loaders (PDF, web), character/token/semantic splitters, ChromaDB and FAISS, four retriever strategies (basic, MMR, multi-query, arXiv), grounded prompts with page citations.
**Agents** — custom tools, tool binding, the tool-execution loop, Tavily search, single- and multi-agent systems.
**Agentic AI (LangGraph)** — typed shared state, nodes and edges, reducers, conditional routing, loops, interrupts.
**Engineering** — Pydantic schemas and validation · FastAPI (routes, bodies, exceptions, uploads) · Docker (images, containers, Dockerfiles, secrets at runtime) · deployment on Streamlit Cloud, Render and Docker Hub.

---

## Things I built that other people can click on

Twenty apps are deployed. These are the ones I would actually put in front of someone.

**GenAI & agents:** Aether (multi-agent assistant with page-citing document analysis, Dockerised) · BankSaathi AI (Hinglish banking explainer with a privacy filter that blocks OTPs) · Ask Your PDF (RAG with citations, not guesses) · Bolo AI (language-detecting multilingual chatbot) · KrishiMitra AI (farming assistant on Chroma) · Flipkart Shopping Assistant · an OmniRoute/OpenRouter client · Daily Tech Intelligence · a LinkedIn post automation workflow · and, as of this week, an Audio Podcast Generator.

**ML:** Cloud Cost Prediction · Shipping Delay (ShipSense) · Employee Attrition · Employee Salary · Loan Approval · Heart Disease · Resume Screening & Ranking · Retail Customer Segmentation · Student Score · Student Success.

**Deep learning:** Credit Card Fraud · Customer Churn · Medical Insurance Cost · Smartphone Addiction · Cat vs Dog · Chest X-Ray Pneumonia · Indian Food Classifier (EfficientNet) · Free Fire Review Sentiment · Sentence Auto-Completer · AI Text Summariser · Time Series Forecasting.

**NLP:** ChatGPT Sentiment Analysis · Spam Email Classifier · Customer Support Ticket Classification.

**Five LangGraph patterns, implemented end to end:** sequential (AI Study Material Generator), parallel (AI Email Intelligence Assistant), conditional (CareerMate AI), iterative (AI Code Reviewer & Bug Fixer), human-in-the-loop (AI Research & Content Generator).

**SQL:** three database projects — e-commerce, library, students — with ER diagrams, sample data, views and reports.

---

## The numbers, which are true but flattering

| | |
|---|---|
| Files in this repo | **807** |
| Jupyter notebooks | **84** |
| Python scripts | **226** |
| SQL scripts | **28** |
| Markdown notes | **77** |
| Deployed demos | **20** |
| Months of learning | **~7** |
| Certificates | **0** *(nobody hands those out for curiosity)* |

---

## What I'm doing right now

Month 5 is closed. Month 6 is open: capstones — fewer, larger builds that join data, model, retrieval, API, container and deployment into one thing a stranger can use. Yesterday was NumPy revision. Before that, 50 interview questions I wrote for myself. Today it is text-to-speech, and a document about the fact that I am writing this document.

The honest summary of the last seven months: I learned to build things, and I learned that the hard part is never the first version. It is the retrieval quality, the edge case, the "not found" path, the model that is confident and wrong. Most of what I know now, I know because something broke.

---

## Footnotes

[^1]: "World English" here means English as it is actually spoken by people who learned it in more than one place at once — a little Mumbai, a little textbook, a little internet. It is not an accent. It is a suspicion that no single version of the language owns the truth.

[^2]: The claim "20 deployed apps" is true. The claim that all 20 are *good* is not being made. Deployment is a low bar. Usefulness is a higher one.

[^3]: I am 17. I mention this not as an excuse but as context: the thing you are reading was assembled by someone who still has to explain to relatives what "BCA" is.

[^4]: This document will be out of date by the time you finish reading it. That is not a bug. That is the point.

---

## Appendix: the same thing, said plainly

I'm Rohit Jha, 17, in my first semester of BCA. I started Python in May and have since covered Python fundamentals, the mathematics for AI, data analysis (NumPy, Pandas, Matplotlib, Seaborn, Plotly), machine learning, deep learning (ANN, CNN, RNN/LSTM/GRU, transformers), NLP, SQL and database design, plus the full Generative AI stack — LLM foundations, RAG, agents, LangGraph workflows, Pydantic, FastAPI and Docker. Alongside the notes I've built and deployed 20+ projects across ML, deep learning, NLP and GenAI. I'm currently in Month 6, working on capstone projects. My most recent work has been a text-to-speech podcast generator and a NumPy revision set with 50 interview questions.

*The plain version is shorter. The long version is truer.*
