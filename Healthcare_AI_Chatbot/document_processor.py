
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_and_split_pdfs(data_folder="data"):
    data_path = Path(__file__).resolve().parent / data_folder

    pdf_files = list(data_path.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF files found inside the data folder.")

    all_documents = []

    for pdf_file in pdf_files:
        loader = PyPDFLoader(str(pdf_file))
        documents = loader.load()

        for document in documents:
            document.metadata["source"] = pdf_file.name

        all_documents.extend(documents)

    print(f"\nTotal PDF files: {len(pdf_files)}")
    print(f"Total pages: {len(all_documents)}")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )   

    chunks = text_splitter.split_documents(all_documents)

    print(f"Total text chunks: {len(chunks)}")

    return chunks


if __name__ == "__main__":
    chunks = load_and_split_pdfs()

    print("\nFirst chunk preview:")
    print(chunks[0].page_content[:500])

    print("\nSource information:")
    print(chunks[0].metadata)
