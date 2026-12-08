# 🏥 Healthcare RAG Assistant

An AI-powered Healthcare Policy Assistant built using **Generative AI, Retrieval-Augmented Generation (RAG), LangChain, ChromaDB, and Ollama**.

This application allows users to ask questions about healthcare insurance policy documents and receive relevant answers using information retrieved from PDF documents.

## 🚀 Project Overview

Healthcare insurance policies contain detailed information about hospitalization coverage, exclusions, waiting periods, benefits, and claim procedures.

Finding specific information manually can be time-consuming.

This project solves that problem using a RAG-based chatbot that retrieves relevant information from healthcare policy PDFs and uses an LLM to generate answers.

## ✨ Features

- Upload and process healthcare policy PDF documents.
- Extract text from PDF documents.
- Split documents into smaller text chunks.
- Generate embeddings using Hugging Face.
- Store document embeddings in ChromaDB.
- Retrieve relevant information using similarity search.
- Generate context-based answers using Ollama Llama 3.2.
- Interactive chatbot interface using Streamlit.
- Local execution without a paid LLM API key.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| LangChain | RAG application framework |
| PyPDF | PDF document processing |
| Hugging Face | Text embedding model |
| ChromaDB | Vector database |
| Ollama | Run LLM locally |
| Llama 3.2 | Answer generation |
| Streamlit | Chatbot user interface |

## 🏗️ Project Architecture

```text
Healthcare Policy PDFs
         |
         v
   PDF Processing
         |
         v
    Text Chunking
         |
         v
  Hugging Face Embeddings
         |
         v
      ChromaDB
         |
         v
    User Question
         |
         v
  Similarity Search
         |
         v
  Retrieved Context
         |
         v
    Ollama Llama 3.2
         |
         v
    AI Generated Answer
         |
         v
   Streamlit Interface
```

## 📂 Project Structure

```text
Healthcare_AI_Chatbot/
│
├── app.py
├── config.py
├── document_processor.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── healthcare_policy.pdf
│
├── chroma_db/
│
└── vectorstore/
```

Note: Database folders are generated locally when the application runs. They are not included in this GitHub repository.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/harish004k/healthcare-RAG-Assistant.git
```

### 2. Navigate to the project folder

```bash
cd healthcare-RAG-Assistant/Healthcare_AI_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and configure Ollama

Download Ollama:

https://ollama.com/download

Download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running before starting the chatbot.

### 7. Add healthcare PDF documents

Create a `data` folder if it does not exist.

Place your healthcare insurance policy PDF files inside it.

### 8. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🧠 RAG Implementation

The project follows three main RAG stages:

**1. Document Ingestion**

- Load healthcare policy PDFs.
- Extract text using PyPDFLoader.
- Split documents into smaller chunks.
- Generate vector embeddings.

**2. Information Retrieval**

- Convert the user's question into an embedding.
- Perform similarity search in ChromaDB.
- Retrieve the top 3 relevant document chunks.

**3. Answer Generation**

- Pass retrieved context and the user's question to the Llama 3.2 model.
- Generate an answer based on the retrieved information.
- Return the response through the chatbot interface.

## 🔍 Example

**User Question:**

What is hospitalization coverage?

**AI Answer:**

Hospitalization coverage is a benefit under the policy that covers expenses incurred for a minimum period of 24 consecutive 'In-patient Care' hours, except for specified procedures/treatments.

*Example response based on the healthcare policy documents used during development.*

## 🔐 Privacy and API Requirements

- Uses Ollama to run the LLM locally.
- No paid Gemini or OpenAI API key is required.
- Healthcare documents are processed locally.
- ChromaDB stores the vector database locally.

## 👨‍💻 Author

**Harish Kumar K.**

GitHub: https://github.com/harish004k

---

⭐ If you find this project useful, feel free to explore the repository.
