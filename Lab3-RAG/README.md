# Lab 3 - RAG (Retrieval-Augmented Generation)

## Auteur
Achraf Tani

## Contexte
TP réalisé dans le cadre du Master IIBDCC (Ingénierie Informatique, Big Data et Cloud Computing).

## Objectifs
- Construire un agent RAG sur un document PDF.
- Interroger une base de données SQLite avec un agent IA.
- Utiliser LangChain et un LLM pour répondre aux questions.

## Structure
```
.
├── part1_rag_pdf.py
├── part2_sql_agent.py
├── acmecorp-employee-handbook.pdf
├── Chinook.db
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

ou

```bash
uv sync
```

## Exécution

### Partie 1

```bash
python part1_rag_pdf.py
```

### Partie 2

```bash
python part2_sql_agent.py
```
