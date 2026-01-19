import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from src.config import VECTOR_STORE_PATH

def load_document(file_path):
    """Load a document based on its extension."""
    if file_path.endswith('.pdf'):
        loader = PyPDFLoader(file_path)
    elif file_path.endswith('.txt'):
        loader = TextLoader(file_path)
    else:
        raise ValueError("Unsupported file format. Use PDF or TXT.")
    return loader.load()

def create_vector_store(documents, persist_directory=VECTOR_STORE_PATH):
    """
    Split documents, create embeddings, and save to ChromaDB.
    """
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    texts = text_splitter.split_documents(documents)
    
    embeddings = OpenAIEmbeddings()
    vector_store = Chroma.from_documents(
        documents=texts, 
        embedding=embeddings, 
        persist_directory=persist_directory
    )
    # Chroma persists automatically in newer versions, but we can return it.
    return vector_store

def get_vector_store():
    """Load existing vector store."""
    embeddings = OpenAIEmbeddings()
    if os.path.exists(VECTOR_STORE_PATH):
         return Chroma(persist_directory=VECTOR_STORE_PATH, embedding_function=embeddings)
    return None
