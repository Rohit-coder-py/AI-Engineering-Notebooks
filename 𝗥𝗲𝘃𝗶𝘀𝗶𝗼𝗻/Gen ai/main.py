
import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Load environment variables
load_dotenv()

# Configure Kimi
llm = ChatOpenAI(
    model="kimi-k3.1-pro",
    openai_api_key=os.getenv("KIMI_API_KEY"),
    openai_api_base="https://api.moonshot.ai/v1",
    temperature=0.7,
)

# Conversation history
chat_history = [
    SystemMessage(
        content="You are a helpful AI assistant. "
                "Explain technical concepts in beginner-friendly language."
    )
]

print("\n🤖 Kimi Chatbot")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    # Add user message
    chat_history.append(HumanMessage(content=user_input))

    try:
        # Get response from Kimi
        response = llm.invoke(chat_history)

        # Add AI response to history
        chat_history.append(AIMessage(content=response.content))

        print(f"\nKimi: {response.content}\n")

    except Exception as e:
        print(f"\nError: {e}\n")
