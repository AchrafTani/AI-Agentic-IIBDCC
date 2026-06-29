# Expert IA RAG

![Python](https://img.shields.io/badge/Python-3.13-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-1.2-green)
![Ollama](https://img.shields.io/badge/Ollama-Local-orange)
![ChromaDB](https://img.shields.io/badge/ChromaDB-VectorDB-purple)
![Licence](https://img.shields.io/badge/Licence-MIT-yellow)

> **Assistant intelligent de recherche documentaire basé sur LangGraph, ChromaDB, Ollama et Hugging Face Embeddings.**

---

# 🎯 Domaine

**Intelligence Artificielle Générative**

Le projet est spécialisé dans le domaine de l'**Informatique**, plus particulièrement l'**Intelligence Artificielle Générative** , les architectures **Agentic AI**, **Retrieval-Augmented Generation (RAG)**, **LangGraph** et les **Large Language Models (LLM)**.

---

# Présentation

**Expert IA RAG** est un assistant conversationnel développé dans le cadre du module **Agentic AI** du Master **Ingénierie Informatique, Big Data et Cloud Computing (IIBDCC)** à l'ENSET Mohammedia.

Le projet implémente une architecture **Agentic Retrieval-Augmented Generation (RAG)** permettant de combiner une base documentaire vectorielle avec un modèle de langage local afin de produire des réponses plus pertinentes et fiables.

---

# Objectif

L'objectif de ce projet est de développer un assistant intelligent capable de :

* analyser la question de l'utilisateur ;
* déterminer si une recherche documentaire est nécessaire ;
* rechercher les documents les plus pertinents dans une base vectorielle ;
* évaluer la pertinence des résultats obtenus ;
* effectuer automatiquement une recherche Web lorsque les informations sont insuffisantes ;
* générer une réponse adaptée ;
* mémoriser les interactions utilisateur.

---

# Fonctionnalités

* ✅ Architecture Agentic RAG avec LangGraph
* ✅ Routage intelligent des questions
* ✅ Recherche documentaire avec ChromaDB
* ✅ Embeddings Hugging Face
* ✅ Modèle de langage local via Ollama
* ✅ Mémoire conversationnelle
* ✅ Recherche Web automatique (DuckDuckGo)
* ✅ Workflow conditionnel avec LangGraph

---

# Architecture de l'agent

Le workflow de l'application suit les étapes suivantes :

1. Analyse de la question.
2. Décision d'utiliser ou non la recherche documentaire.
3. Recherche des documents dans la base vectorielle.
4. Évaluation de la pertinence des documents.
5. Recherche Web si les informations sont insuffisantes.
6. Génération de la réponse.
7. Sauvegarde de la conversation en mémoire.

---

# Démonstration

## Recherche documentaire (RAG)

L'assistant répond à partir de la base documentaire vectorielle.

![Recherche documentaire](screenshots/rag-demo.png)

---

## Recherche Web (Fallback)

Lorsque la base documentaire ne contient pas suffisamment d'informations, l'assistant effectue automatiquement une recherche Web.

![Recherche Web](screenshots/web-search-demo.png)

---

# Workflow LangGraph

Le schéma suivant illustre l'architecture complète de l'agent.

![Workflow](screenshots/graph.png)

---

# 📁 Structure du projet

```text
Evaluation-finale-achraf-tani/

├── documents/
├── screenshots/
├── src/
│   ├── config.py
│   ├── graph.py
│   ├── llm.py
│   ├── memory.py
│   ├── nodes.py
│   ├── state.py
│   ├── tools.py
│   └── vectorstore.py
│
├── vector_db/
├── main.py
├── generate_graph.py
├── requirements.txt
└── README.md
```

---

# Installation

## 1. Cloner le dépôt

```bash
git clone <repository_url>
cd Evaluation-finale-achraf-tani
```

## 2. Créer un environnement virtuel

```bash
python -m venv .venv
```

## 3. Activer l'environnement

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

## 5. Démarrer Ollama

```bash
ollama serve
```

Télécharger le modèle utilisé :

```bash
ollama pull llama3.2
```

---

# Exécution

Lancer l'application :

```bash
python main.py
```

---

# Exemple d'utilisation

```text
Question :
What is LangGraph?

Réponse :

LangGraph is a workflow management system used in Agentic AI systems,
particularly for tasks requiring multiple reasoning steps.
```

---

# Technologies utilisées

* Python
* LangGraph
* LangChain
* Ollama
* ChromaDB
* Hugging Face Embeddings
* DuckDuckGo Search

---

# Auteur

**Achraf Tani**

Master Ingénierie Informatique, Big Data et Cloud Computing (IIBDCC)

ENSET Mohammedia
