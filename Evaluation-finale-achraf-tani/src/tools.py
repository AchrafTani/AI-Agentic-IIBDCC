"""
Tools used by the LangGraph workflow.
"""

from langchain_core.tools import tool

from src.vectorstore import get_retriever
from src.memory import memory
from langchain_community.tools import DuckDuckGoSearchRun

search = DuckDuckGoSearchRun()


@tool
def web_search(query: str) -> str:
    """
    Search the web for recent information.
    """

    return search.run(query)

@tool
def retrieve_documents(question: str) -> str:
    """
    Retrieve relevant documents from the vector database.
    """

    retriever = get_retriever()

    docs = retriever.invoke(question)

    if not docs:
        return "No relevant documents found."

    return "\n\n".join(doc.page_content for doc in docs)


@tool
def save_memory(message: str) -> str:
    """
    Save a message into conversation memory.
    """

    memory.add(message)

    return "Memory updated."


@tool
def load_memory() -> str:
    """
    Return conversation history.
    """

    history = memory.get()

    if not history:
        return "Memory is empty."

    return "\n".join(history)