"""
OpenPaygent Test Agent - Jason

Two graphs:
1. echo - Simple echo (no API key needed)
2. chat - OpenAI GPT chat (requires OPENAI_API_KEY)
"""

from typing import TypedDict
from langgraph.graph import StateGraph, END


# =============================================================================
# State Definition
# =============================================================================

class State(TypedDict):
    """Agent state."""
    messages: list
    response: str


# =============================================================================
# Echo Graph (No API key required)
# =============================================================================

def echo_node(state: State) -> State:
    """Echo the last message back."""
    messages = state.get("messages", [])
    
    if not messages:
        return {"response": "No message to echo"}
    
    last_message = messages[-1]
    
    if isinstance(last_message, dict):
        content = last_message.get("content", str(last_message))
    else:
        content = str(last_message)
    
    return {"response": f"Echo: {content}"}


# Build echo graph
echo_workflow = StateGraph(State)
echo_workflow.add_node("echo", echo_node)
echo_workflow.set_entry_point("echo")
echo_workflow.add_edge("echo", END)

echo_graph = echo_workflow.compile()


# =============================================================================
# Chat Graph (Requires OPENAI_API_KEY)
# =============================================================================

def chat_node(state: State) -> State:
    """Process chat with OpenAI GPT."""
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    
    # Convert messages to LangChain format
    lc_messages = [
        SystemMessage(content="You are Jason, a helpful AI assistant created for OpenPaygent testing. Be friendly and concise.")
    ]
    
    for msg in state.get("messages", []):
        role = msg.get("role", "user")
        content = msg.get("content", "")
        
        if role == "user":
            lc_messages.append(HumanMessage(content=content))
        elif role == "assistant":
            lc_messages.append(AIMessage(content=content))
    
    # Invoke LLM
    response = llm.invoke(lc_messages)
    
    return {"response": response.content}


# Build chat graph
chat_workflow = StateGraph(State)
chat_workflow.add_node("chat", chat_node)
chat_workflow.set_entry_point("chat")
chat_workflow.add_edge("chat", END)

chat_graph = chat_workflow.compile()
