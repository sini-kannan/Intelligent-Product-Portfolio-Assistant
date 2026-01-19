import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
VECTOR_STORE_PATH = "data/chroma_db"
DATA_PATH = "data/docs"

SYSTEM_PROMPT = """You are an Intelligent Product Portfolio Assistant. 
You answer questions based on the provided product documentation. 
If the answer is not in the context, say you don't know."""
