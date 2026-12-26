import streamlit as st

import llm
import rag

st.set_page_config(page_title="HR Smart Assistant", page_icon="💼")
st.title("HR Smart Assistant")
st.caption("Educational prototype using fictional policies. "
           "Do not enter personal or confidential information.")


@st.cache_resource
def load():
    return rag.load_resources()


try:
    model, index, chunks = load()
except Exception:
    st.error("The search files could not be loaded. Check vector_store.")
    st.stop()

with st.sidebar:
    st.header("Available documents")
    for name in sorted({c["source"] for c in chunks}):
        st.write(name)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about leave, pay, attendance or benefits")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching the policies..."):
                found = rag.search(question, model, index, chunks)
                answer = llm.get_answer(
                    question, found, st.secrets["GROQ_API_KEY"])
                answer = answer.replace("Source:", "\n\nSource:")
        except Exception:
            answer = ("The answer could not be generated. Check the Groq "
                      "API key, or wait a minute and try again.")
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
