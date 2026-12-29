import streamlit as st

from src.graph import graph

st.title("Sajib Electronics support")
st.caption("Ask about delivery, returns, refunds or warranty.")

if "chat" not in st.session_state:
    st.session_state.chat = []
for role, text in st.session_state.chat:
    st.chat_message(role).write(text)

if question := st.chat_input("Type your question"):
    st.chat_message("user").write(question)
    try:
        with st.spinner("Checking"):
            result = graph.invoke({"question": question})
        reply = result["answer"]
    except Exception as e:
        print(e)
        reply = "Something went wrong. Please try again."
    st.chat_message("assistant").write(reply)
    st.session_state.chat += [("user", question), ("assistant", reply)]
