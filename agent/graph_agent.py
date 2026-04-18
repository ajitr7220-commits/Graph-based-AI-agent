from langgraph.graph import StateGraph,END
from langchain_groq import ChatGroq
from rag.rag import get_rag_context
from tools.memory import save_memory_tool, get_memory_tool
from typing import TypedDict
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


#LLM
llm = ChatGroq(
    api_key= api_key,
    model="llama-3.1-8b-instant"
)



#NOde 1 : Think (LLM decides action)
def think(state):
    user_input = state.get("input", "")


    prompt = f"""
You are an AI agent.

Decide ONE word only:

- If user wants to save info (like name, preference) → MEMORY_SAVE
- If user asks about past info → MEMORY_GET
- If user asks about documents → RAG
- Otherwise → GENERAL

Input: {user_input}
"""

    raw = llm.invoke(prompt).content.strip().upper()

    if "RAG" in raw:
        decision = "RAG"
    elif "MEMORY_SAVE" in raw:
        decision = "MEMORY_SAVE"
    elif "MEMORY_GET" in raw:
        decision = "MEMORY_GET"
    else:
        decision = "GENERAL"

    print("DEBUG decision:", decision)


    return {
        "input": user_input,
        "decision": decision,
        "output": ""
    }

    


# NODE 2: ACT (execute tool)
def act(state):
    print("ACT NODE started")

    user_input = state.get("input", "")
    decision = state.get("decision", "")

    if decision == "RAG":

        context = get_rag_context (user_input)

        print(" RAG context:", context)

        # 🔥 Step 2: LLM generates answer
        prompt = f"""
You are an AI assistant.

Use ONLY the context below.
If answer not found, say "I don't know".

Context:
{context}

Question:
{user_input}

Answer:
"""
        output = llm.invoke(prompt).content

    elif decision == "MEMORY_SAVE":
        output = save_memory_tool(user_input)

    elif decision == "MEMORY_GET":
        output = get_memory_tool()

    else:
        # GENERAL LLM
        output = llm.invoke(user_input).content

    print("ACT output:", output)

    return {
        "input": user_input,
        "decision": decision,
        "output": output
    }




# BUILD GRAPH
graph = StateGraph(dict)

graph.add_node("think", think)
graph.add_node("act", act)

graph.set_entry_point("think")

graph.add_edge("think", "act")
graph.add_edge("act", END)

app = graph.compile()



def run_agent(user_input):
    result = app.invoke({"input": user_input})

    print("FINAL RESULT:", result) 

    return result["output"]

           

    
    


    




