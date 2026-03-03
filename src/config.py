"""Configuration for the High-Altitude Knowledge Bot."""

from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DB_DIR = PROJECT_ROOT / "chrome_langchain_db"

# Model settings
EMBEDDING_MODEL = "mxbai-embed-large"
LLM_MODEL = "llama3.1:latest"

# RAG settings
COLLECTION_NAME = "high_altitude_knowledge"
RETRIEVER_K = 5
