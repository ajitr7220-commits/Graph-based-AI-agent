import streamlit as st
from agent.graph_agent import run_agent

st.set_page_config(page_title="AI Agent", page_icon="🤖")

st.title("🤖 LangGraph AI Agent")
st.write("Chat with your AI agent (with memory + RAG)")

# session memory (chat history)
if "messages" not in st.session_state:
    st.session_state.messages = []

# display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# user input
user_input = st.chat_input("Type your message...")

if user_input:
    # show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    with st.chat_message("user"):
        st.markdown(user_input)

    # get AI response
    response = run_agent(user_input)

    # show AI response
    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})