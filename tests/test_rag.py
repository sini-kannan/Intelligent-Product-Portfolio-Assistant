import os
import sys

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.vector_store import create_vector_store, get_vector_store
from langchain.docstore.document import Document

def test_rag_flow():
    print("Testing RAG Flow...")
    
    # 1. Create dummy docs
    docs = [
        Document(page_content="The new product 'AlphaX' costs $500.", metadata={"source": "pricing.txt"}),
        Document(page_content="AlphaX has a battery life of 24 hours.", metadata={"source": "specs.txt"})
    ]
    
    # 2. Ingest
    print("Ingesting...")
    vector_store = create_vector_store(docs, persist_directory="data/test_db")
    
    # 3. Retrieve
    print("Retrieving...")
    retriever = vector_store.as_retriever()
    results = retriever.get_relevant_documents("How much is AlphaX?")
    
    assert len(results) > 0
    print(f"Top result: {results[0].page_content}")
    print("Test Passed!")

if __name__ == "__main__":
    test_rag_flow()
