import os
from dotenv import load_dotenv
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from load import DEFAULT_PDF, load_pdf
from split import split_text

load_dotenv()

def build_vector_store(documents, embedding=None):
    if embedding is None:
        if not os.getenv("GOOGLE_API_KEY"):
            raise ValueError("Set GOOGLE_API_KEY in .env or pass an embedding model to build_vector_store().")
        embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

    vector_store = InMemoryVectorStore(embedding)
    vector_store.add_documents(documents)
    return vector_store

if __name__ == "__main__":
    chunks = split_text(load_pdf(DEFAULT_PDF))
    vector_store = build_vector_store(chunks)
    print(f"Indexed {len(chunks)} chunks")

