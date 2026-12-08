
from itertools import chain
from pathlib import Path
import hashlib

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from document_processor import load_and_split_pdfs


def create_vector_database():

    print("Loading healthcare PDF documents...")

    chunks = load_and_split_pdfs()

    print("\nLoading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("\nCreating ChromaDB vector database...")

    database_folder = "chroma_db"

    vector_store = Chroma(
        collection_name="healthcare_documents",
        embedding_function=embeddings,
        persist_directory=database_folder
    )

    ids = []

    for index, chunk in enumerate(chunks):
        content = (
            chunk.metadata.get("source", "")
            + str(chunk.metadata.get("page", ""))
            + chunk.page_content
        )

        chunk_id = hashlib.sha256(content.encode("utf-8")).hexdigest()
        ids.append(chunk_id)

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    print("\nVector database created successfully!")
    print(f"Total chunks stored: {len(chunks)}")

    return vector_store


def search_documents(question, vector_store):

    results = vector_store.similarity_search(
        question,
        k=3
    )

    return results

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)



def generate_answer(question, vector_store):

    results = search_documents(question, vector_store)

    context = "\n\n".join(
        [document.page_content for document in results]
    )

    results = search_documents(question, vector_store)

    context = "\n\n".join(
        [document.page_content for document in results]
    )

    prompt = ChatPromptTemplate.from_template("""
    You are a healthcare insurance policy assistant.

    Answer the question using only the given context.

    If the answer is not available in the context,
    say "The information is not available in the provided documents."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """)

    chain = prompt | llm
    print("\nSending retrieved context to Llama 3.2...")
    response = chain.invoke({
        "context": context,
        "question": question
    })
    print("\nLlama 3.2 response received!")
    answer = response.content

    if isinstance(answer, list):
        answer = "\n".join(
            item["text"]
            for item in answer
            if isinstance(item, dict) and item.get("type") == "text"
    )

    return answer

if __name__ == "__main__":

    vector_store = create_vector_database()

    question = "What is hospitalization coverage?"

    answer = generate_answer(question, vector_store)

    print("\nUser Question:")
    print(question)

    print("\nAI Answer:")
    print(answer)