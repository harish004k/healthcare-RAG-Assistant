
import os
import streamlit as st

st.set_page_config(
    page_title="Healthcare AI Assistant",
    page_icon="🏥",
    layout="wide"
)

try:
    os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]
except Exception:
    pass

from rag_pipeline import create_vector_database, generate_answer

st.set_page_config(
    page_title="Healthcare AI Assistant",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background: #f5f8fc;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #102c46, #176b78);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #d9edf0;
    font-size: 16px;
}

.stChatMessage {
    background: white;
    border: 1px solid #e4ebf2;
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 12px;
}

.stChatInput textarea {
    border-radius: 14px;
}

section[data-testid="stSidebar"] {
    background: #edf3f8;
}

div.stButton > button {
    border-radius: 10px;
    border: 1px solid #176b78;
}

</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_database():
    return create_vector_database()


with st.sidebar:

    st.title("🏥 Healthcare AI")

    st.caption("Your healthcare policy assistant")

    st.divider()

    st.subheader("About")

    st.write(
        "Ask questions about your healthcare "
        "insurance policy documents."
    )

    st.divider()

    st.subheader("Technology")

    st.write("🐍 Python")
    st.write("🔗 LangChain")
    st.write("🧠 ChromaDB")
    st.write("🤗 Hugging Face")
    st.write("Gemini 3.5 LLM")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


st.markdown("""
<div class="hero">
    <h1>🏥 Healthcare AI Assistant</h1>
    <p>
        Your intelligent assistant for healthcare insurance policies.
        Ask questions and get answers from your policy documents.
    </p>
</div>
""", unsafe_allow_html=True)


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.spinner("Loading healthcare knowledge base..."):
    vector_store = load_database()


if not st.session_state.messages:

    st.subheader("How can I help you today?")

    st.caption("Choose a question or type your own.")

    suggestions = [
        "What is hospitalization coverage?",
        "What are the waiting periods?",
        "What are the policy exclusions?",
        "How can I file a claim?"
    ]

    cols = st.columns(2)

    for index, suggestion in enumerate(suggestions):

        with cols[index % 2]:

            if st.button(
                suggestion,
                key=f"question_{index}",
                use_container_width=True
            ):

                st.session_state.pending_question = suggestion
                st.rerun()


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


question = st.chat_input(
    "Ask anything about your healthcare policy..."
)

if "pending_question" in st.session_state:

    question = st.session_state.pop("pending_question")


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching policy documents..."):

            try:
                answer = generate_answer(
                    question,
                    vector_store
                )

                st.markdown(answer)

            except Exception as error:

                answer = (
                    "Sorry, I could not generate an answer. "
                    "Please try again."
                )

                st.error(answer)
                st.exception(error)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
