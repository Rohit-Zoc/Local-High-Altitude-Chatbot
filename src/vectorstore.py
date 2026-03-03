"""Vector store setup and document loading for high-altitude knowledge."""

import os
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings

from .config import COLLECTION_NAME, DB_DIR, EMBEDDING_MODEL, DATA_DIR


def get_embeddings() -> OllamaEmbeddings:
    """Initialize Ollama embeddings."""
    return OllamaEmbeddings(model=EMBEDDING_MODEL)


def create_documents_from_data() -> list[Document]:
    """Load high-altitude knowledge documents from data directory."""
    documents = []
    data_dir = Path(DATA_DIR)
    
    if not data_dir.exists():
        data_dir.mkdir(parents=True, exist_ok=True)
        return documents
    
    # Load from CSV files
    for csv_path in data_dir.glob("*.csv"):
        import pandas as pd
        df = pd.read_csv(csv_path)
        for i, row in df.iterrows():
            content = " ".join(str(v) for k, v in row.items() if pd.notna(v) and str(v).strip())
            # Chroma accepts only str, int, float, bool
            metadata = {}
            for k, v in row.items():
                if pd.notna(v) and isinstance(v, (str, int, float, bool)):
                    metadata[str(k)] = v
                elif pd.notna(v):
                    metadata[str(k)] = str(v)
            documents.append(Document(page_content=content, metadata=metadata))
    
    # Load from text files
    for txt_path in data_dir.glob("*.txt"):
        with open(txt_path, "r", encoding="utf-8") as f:
            content = f.read()
        documents.append(Document(page_content=content, metadata={"source": txt_path.name}))
    
    return documents


def get_vector_store(embedding_function=None, add_documents: bool = True):
    """Get or create the Chroma vector store with high-altitude knowledge."""
    if embedding_function is None:
        embedding_function = get_embeddings()
    
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=str(DB_DIR),
        embedding_function=embedding_function,
    )
    
    if add_documents:
        docs = create_documents_from_data()
        if docs:
            ids = [str(i) for i in range(len(docs))]
            vector_store.add_documents(documents=docs, ids=ids)
    
    return vector_store


def get_retriever(k: int = 5):
    """Get the retriever for RAG queries."""
    db_path = Path(DB_DIR)
    add_docs = not db_path.exists() or not (db_path / "chroma.sqlite3").exists()
    vector_store = get_vector_store(add_documents=add_docs)
    return vector_store.as_retriever(search_kwargs={"k": k})
