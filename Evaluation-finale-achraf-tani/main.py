"""
Entry point for RAG Expert.
"""

from src.graph import build_graph


def main():

    graph = build_graph()

    print("=" * 70)
    print("                    Expert IA RAG")
    print("     Votre assistant intelligent de recherche documentaire")
    print("=" * 70)
    print("Tapez 'exit' pour quitter.")

    while True:

        question = input("\nQuestion > ")

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        state = {
            "question": question,
            "retrieved_docs": [],
            "context": "",
            "answer": "",
            "use_retrieval": False,
            "memory": [],
        }

        result = graph.invoke(state)

        print("\nAnswer:\n")
        print(result["answer"])


if __name__ == "__main__":
    main()