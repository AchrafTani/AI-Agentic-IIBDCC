"""
Vector store management for RAG Expert.
"""
_retriever = None
from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.config import (
    DOCUMENTS_DIR,
    VECTOR_DB_DIR,
    EMBEDDING_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K,
)


def load_documents():
    """
    Load all markdown documents.
    """
    loader = DirectoryLoader(
        DOCUMENTS_DIR,
        glob="**/*.md",
        loader_cls=TextLoader,
    )

    return loader.load()


def split_documents(documents):
    """
    Split documents into chunks.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

    return splitter.split_documents(documents)


def get_embeddings():
    """
    Initialize embedding model.
    """
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )


def build_vectorstore():

    embeddings = get_embeddings()

    if Path(VECTOR_DB_DIR).exists() and any(Path(VECTOR_DB_DIR).iterdir()):
        return Chroma(
            persist_directory=str(VECTOR_DB_DIR),
            embedding_function=embeddings,
        )

    documents = load_documents()
    chunks = split_documents(documents)

    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(VECTOR_DB_DIR),
    )


def get_retriever():
    global _retriever

    if _retriever is None:
        vectorstore = build_vectorstore()

        _retriever = vectorstore.as_retriever(
            search_kwargs={"k": TOP_K}
        )

    return _retriever