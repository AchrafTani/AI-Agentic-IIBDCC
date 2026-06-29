"""
Graph nodes for RAG Expert.
"""

from src.state import GraphState
from src.llm import get_llm
from src.tools import retrieve_documents, save_memory, web_search


def web_search_node(state: GraphState) -> GraphState:
    """
    Search the web when the vector database
    doesn't contain enough information.
    """

    result = web_search.invoke(state["question"])

    state["context"] = result

    return state

llm = get_llm()

def analyze_question_node(state: GraphState) -> GraphState:
    """
    Analyze the question and decide if retrieval is required.
    """

    question = state["question"].lower()

    rag_keywords = [
        "rag",
        "langgraph",
        "langchain",
        "embedding",
        "vector",
        "memory",
        "state",
        "workflow",
        "tool",
        "retrieval",
        "agent",
    ]

    state["use_retrieval"] = any(
        keyword in question
        for keyword in rag_keywords
    )

    return state

def route_question(state: GraphState) -> str:
    """
    Route the workflow depending on the question.
    """

    if state["use_retrieval"]:
        return "USE_RAG"

    return "DIRECT_CHAT"

def retrieve_node(state: GraphState) -> GraphState:
    """
    Retrieve relevant documents from the vector store.
    """

    question = state["question"]

    context = retrieve_documents.invoke(question)

    state["context"] = context

    return state

def grade_documents_node(state: GraphState) -> GraphState:
    """
    Check if retrieved context is sufficient.
    """

    context = state["context"]

    if context == "No relevant documents found." or not context.strip():
        state["documents_relevant"] = False
    else:
        state["documents_relevant"] = True

    return state

def route_documents(state: GraphState) -> str:
    """
    Route after grading documents.
    """

    if state["documents_relevant"]:
        return "GENERATE"

    return "WEB_SEARCH"

def generate_answer_node(state: GraphState) -> GraphState:
    """
    Generate the final answer.
    """

    # Direct conversation (no retrieval needed)
    if not state["use_retrieval"]:

        prompt = f"""
You are Expert IA RAG.

You are a helpful AI assistant.

Answer naturally to the user's message.

Question:
{state["question"]}
"""

    # RAG mode
    else:

        prompt = f"""
You are Expert IA RAG.

Use only the information contained in the context below.

If the context is insufficient to answer the question, reply:

I don't have enough information in the knowledge base.

Context:
{state["context"]}

Question:
{state["question"]}

Answer:
"""
    
    response = llm.invoke(prompt)

    state["answer"] = response.content

    return state
    

def save_memory_node(state: GraphState) -> GraphState:
    """
    Save the interaction into memory.
    """

    save_memory.invoke(
        f"Question: {state['question']}\nAnswer: {state['answer']}"
    )

    return state