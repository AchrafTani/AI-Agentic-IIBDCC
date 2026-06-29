"""
LLM initialization for RAG Expert.

This module creates and returns the language model
used across the LangGraph workflow.
"""

from langchain_ollama import ChatOllama

from src.config import LLM_MODEL, TEMPERATURE


def get_llm() -> ChatOllama:
    """
    Initialize the Ollama language model.

    Returns:
        ChatOllama: Configured language model.
    """
    return ChatOllama(
        model=LLM_MODEL,
        temperature=TEMPERATURE,
    )