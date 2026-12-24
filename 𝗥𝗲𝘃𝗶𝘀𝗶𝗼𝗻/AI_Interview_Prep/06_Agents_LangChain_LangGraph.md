# AI Agents, LangChain and LangGraph

**1. What is an AI agent?**
"It's an LLM system that can decide what to do next, use tools like search or a database, look at the result and continue until the task is done. A simple chatbot mainly replies, while an agent can take actions."

**2. How does tool calling work?**
"We describe each tool with its name, purpose and arguments. The model returns which tool it wants and with what inputs. Our code actually runs it and sends the result back to the model."

**3. LangChain vs LangGraph?**
"LangChain gives the building blocks, like models, prompts, retrievers and tools. LangGraph is for building stateful workflows as a graph, with branches and loops. I'd use it when I need more control over the flow."

**4. Explain the main LangGraph concepts.**
"State is the shared data. Nodes are the steps that do the work. Edges decide what runs next, and conditional edges choose a path based on the state. Checkpointing saves progress, and interrupts let a human step in."

**5. Which workflow patterns have you built?**
"Sequential, in a study material generator. Parallel, in email intelligence. Conditional routing, in CareerMate. A loop, in a code reviewer and bug fixer. And human-in-the-loop, in a research and content generator."
(Keep only the ones you built yourself.)

**6. What is a multi-agent system?**
"It splits work between specialised agents, for example one for research and one for documents, with a supervisor or router coordinating them. It's useful for complex tasks, but it adds cost and complexity, so I wouldn't use it where one agent is enough."

**7. What is LCEL?**
"It's LangChain's way of composing steps, using the pipe operator. For example, prompt, then model, then output parser. It also supports parallel execution and streaming."

**8. How can agents fail, and how do you handle it?**
"They can pick the wrong tool, send bad arguments, loop forever or become expensive. I'd set a maximum number of steps, write clear tool descriptions, validate arguments and log every step."

**9. How does memory work in a chatbot?**
"The model itself doesn't remember between calls, so we send the history with each request. When it gets long, we summarise or keep only recent messages. In Streamlit, I can keep it in session state."

**10. What is the ReAct pattern?**
"It's reason, act, observe. The model decides what's needed, calls a tool, reads the result and repeats until it can answer."

**11. When would you NOT use an agent? (new)**
"If the steps are fixed and known, a normal chain or plain code is cheaper, faster and more predictable. I use an agent when the path depends on the input."

**12. What is MCP? (new)**
"MCP is the Model Context Protocol. It's an open standard for connecting AI applications to tools and data sources, so each integration doesn't have to be built from scratch."

**13. How do you test an agent? (new)**
"I make test tasks with expected outcomes. I check the final answer, and also which tools were called, how many steps it took and what it cost."
