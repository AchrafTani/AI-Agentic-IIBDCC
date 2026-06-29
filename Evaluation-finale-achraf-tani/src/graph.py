"""
LangGraph workflow definition.
"""

from langgraph.graph import StateGraph, START, END

from src.state import GraphState
from src.nodes import (
    analyze_question_node,
    route_question,
    retrieve_node,
    generate_answer_node,
    save_memory_node,
    grade_documents_node,
    route_documents,
    web_search_node
)

def build_graph():
    """
    Build and compile the LangGraph workflow.
    """

    workflow = StateGraph(GraphState)

    # Nodes
    workflow.add_node("Analyze Question", analyze_question_node)
    workflow.add_node("Retrieve Documents", retrieve_node)
    workflow.add_node("Grade Documents", grade_documents_node)
    workflow.add_node("Web Search", web_search_node)
    workflow.add_node("Generate Answer", generate_answer_node)
    workflow.add_node("Save Memory", save_memory_node)

    # Flow
    workflow.add_conditional_edges(
        "Analyze Question",
        route_question,
        {
            "USE_RAG": "Retrieve Documents",
            "DIRECT_CHAT": "Generate Answer",
        },
    )

    workflow.add_conditional_edges(
        "Grade Documents",
        route_documents,
        {
            "GENERATE": "Generate Answer",
            "WEB_SEARCH": "Web Search",
        },
    )
    workflow.add_edge(START, "Analyze Question")
    workflow.add_edge("Retrieve Documents", "Grade Documents")
    workflow.add_edge("Web Search", "Generate Answer")
    workflow.add_edge("Generate Answer", "Save Memory")
    workflow.add_edge("Save Memory", END)

    return workflow.compile()