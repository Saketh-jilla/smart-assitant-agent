import streamlit as st
from langchain_core.messages import HumanMessage
from main import app

st.title("Smart Assistant Agent")
st.write("Calculator, Weather aur Search - Agent will decide ")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("ask anything...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Agent soch raha hai..."):
        result = app.invoke({"messages": [HumanMessage(content=question)]})
        answer = result["messages"][-1].content
        answer = answer.replace(r"\times", "x").replace("{", "").replace("}", "").replace(r"\(", "").replace(r"\)", "").replace("$", "")

    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.write(answer)