
from langchain_ollama import ChatOllama

# Connect LangChain to your local Ollama model
llm = ChatOllama(
    model="qwen3:4b",
    temperature=0.7,
)

# Ask a question
response = llm.invoke("Explain RAG in simple English.")

# Print the response
print(response.content)
