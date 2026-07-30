import os
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

from prompts import PROMPT

load_dotenv()

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS vector store
from vector_store import build_vector_store

if not os.path.exists("faiss_index/index.faiss"):
    print("Building FAISS index...")
    build_vector_store()

vector_store = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

# Create retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# Load Groq LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

# Build chain
chain = PROMPT | llm | StrOutputParser()


def ask_hr(question):
    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    answer = chain.invoke(
        {
            "context": context,
            "question": question
        }
    )

    return answer, docs


if __name__ == "__main__":
    while True:
        question = input("\nAsk HR: ")

        if question.lower() == "exit":
            break

        answer, _ = ask_hr(question)

        print("\nAnswer:")
        print(answer)