from typing import TypedDict


class GraphState(TypedDict):
    question: str
    retrieved_docs: list[str]
    context: str
    answer: str

    use_retrieval: bool
    documents_relevant: bool

    memory: list[str]