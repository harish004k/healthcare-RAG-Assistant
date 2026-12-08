
import streamlit as st

from rag_pipeline import create_vector_database, generate_answer


st.set_page_config(
    page_title="Healthcare AI Assistant",
    page_icon="🏥",
    layout="centered"
)


@st.cache_resource
def load_vector_database():
    return create_vector_database()


st.title("🏥 Healthcare AI Assistant")

st.caption("Ask questions about your healthcare insurance policy documents.")


with st.spinner("Loading Healthcare RAG database..."):
    vector_store = load_vector_database()


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:
    st.header("Healthcare Assistant")

    st.write("Powered by:")
    st.write("- Python")
    st.write("- LangChain")
    st.write("- ChromaDB")
    st.write("- Ollama Llama 3.2")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


question = st.chat_input("Ask your healthcare question...")


if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching healthcare documents and generating answer..."):

            answer = generate_answer(question, vector_store)

            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
