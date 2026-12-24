# Project Explanation Guide

## Spoken template (about 2 minutes)
> "I'd like to talk about [project]. The problem was [who faces what], and I wanted to [goal].
> The input is [data type, source and size]. The flow is simple: [input -> processing -> model -> output].
> I used [tech stack]. I chose [important tool] because [reason].
> The hardest part was [challenge]. I first checked [what], then I changed [what], and the result was [real outcome].
> To test it, I [evaluation method]. The current limitation is [limitation], and the next thing I'd improve is [improvement]."

## Master 4-5 projects
- **Aether** (multi-agent GenAI workspace: PDF RAG + web research)
- **KrishiMitra AI** (RAG for farmers)
- **Ask-Your-PDF** (RAG basics + sources)
- **One ML project** (Customer Churn / Fraud Detection)
- **One DL project** (Cats vs Dogs / Indian Food / Facial Emotion)

## Common follow-ups

**Why this model, chunk size or vector DB?**
"I chose it mainly because [reason]. I also considered [alternative], but [trade-off]."

**How do you know it works?**
"I tested it with [number] questions or a separate test set and checked [metric]. It did well on [case] and struggled with [case]."

**What if the document is 500 pages?**
"I'd index it in batches, keep page numbers as metadata and retrieve only the relevant chunks."

**What if the LLM answers wrongly?**
"I'd check retrieval first, then the prompt. I'd show sources and let it say when it doesn't know."

**How would you scale it for 10,000 users?**
"I haven't run it at that scale, but I'd add multiple instances, caching, a queue for slow jobs, rate limits and monitoring."

**How do you handle cost and latency?**
"Caching, shorter context, smaller models for easy tasks and streaming."

**What would you do differently?**
"I'd set up evaluation from the beginning, so I could measure every change instead of judging by feel."

**Did you build it yourself? Did you use AI tools? (new)**
"I used [tools] for [tasks]. I made [decisions] myself, and I can walk you through any part of the code."

**What was your exact contribution? (new)**
"I handled [parts]. [Anything taken from a tutorial or library] I used as a base, and then I [your changes]."

**Who would use this, and what value does it give? (new)**
"It's meant for [users]. It saves them [time or effort] by [how]."
