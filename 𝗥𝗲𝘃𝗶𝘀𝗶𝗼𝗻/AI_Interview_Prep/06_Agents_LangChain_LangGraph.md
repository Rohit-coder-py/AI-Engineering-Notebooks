# AI Agents, LangChain and LangGraph

**1. What is an AI agent?**
LLM that can decide actions, use tools (search, APIs, DB), observe results and loop until goal is done. Chatbot = answers; agent = acts.

**2. Tool calling?**
Describe tools (name, args schema) to the LLM; it outputs which tool to call with arguments; your code executes it and returns the result to the LLM.

**3. LangChain vs LangGraph?**
LangChain: building blocks (models, prompts, chains, retrievers, tools). LangGraph: stateful graph-based workflows with nodes, edges, loops, conditions, human-in-the-loop. Use it for complex, controllable agent flows.

**4. LangGraph concepts?**
State (shared data), Nodes (functions), Edges (flow), Conditional edges (routing), checkpointing, interrupts.

**5. Workflow patterns you built?** Sequential (study material generator), Parallel (email intelligence), Conditional (CareerMate routing), Iterative (code reviewer and bug fixer loop), Human-in-the-loop (research and content generator).

**6. What is a multi-agent system?** Multiple specialised agents (e.g. researcher, document agent, writer) coordinated by a supervisor/router. (Aether.)

**7. LCEL / Runnables?** Composable pipeline using `|`. RunnableSequence, Parallel, Lambda, Passthrough.

**8. Agent failure modes?** Wrong tool choice, infinite loops, hallucinated arguments, cost/latency. Fix with max iterations, clear tool descriptions, validation, logging.

**9. Memory in chatbots?** Pass chat history in prompt, summarize older turns, or use state/session store (`st.session_state` in Streamlit).

**10. ReAct pattern?** Reason -> Act (tool) -> Observe, repeated.
