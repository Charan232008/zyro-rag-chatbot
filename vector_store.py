import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DATA_FOLDER = "data"
VECTOR_DB_PATH = "faiss_index"


def load_documents():
    documents = []

    pdf_files = [
        file for file in os.listdir(DATA_FOLDER)
        if file.lower().endswith(".pdf")
    ]

    print(f"Found {len(pdf_files)} PDF files")

    for pdf in pdf_files:
        pdf_path = os.path.join(DATA_FOLDER, pdf)

        loader = PyPDFLoader(pdf_path)

        pages = loader.load()

        documents.extend(pages)

    print(f"Loaded {len(documents)} pages")

    return documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    return chunks


def create_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


def build_vector_store():

    print("\nLoading PDFs...\n")

    documents = load_documents()

    print("\nSplitting documents...\n")

    chunks = split_documents(documents)

    print("\nCreating embeddings...\n")

    embeddings = create_embeddings()

    print("\nBuilding FAISS Vector Database...\n")

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vector_store.save_local(VECTOR_DB_PATH)

    print("\n✅ FAISS Vector Store Created Successfully!")


if __name__ == "__main__":
    build_vector_store()