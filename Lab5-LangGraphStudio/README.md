# LAB 5 – LangGraph Studio et Systèmes Multi-Agents

**Master Ingénierie Informatique, Big Data & Cloud Computing (IIBDCC)**

## Présentation

Ce laboratoire regroupe deux travaux pratiques consacrés à l'écosystème **LangGraph** :

- Découverte de **LangGraph Studio** pour visualiser, exécuter et déboguer un agent.
- Conception d'un **système multi-agents** où un agent principal délègue des tâches à des agents spécialisés.

L'objectif est de comprendre comment construire des workflows d'agents IA, observer leur exécution et faciliter leur mise au point grâce à LangGraph Studio.

## Contenu du projet

```
.
├── agent_simple.py      # Agent simple utilisé avec LangGraph Studio
├── multi_agents.py      # Exemple d'un système multi-agents
├── langgraph.json       # Configuration des graphes LangGraph
├── pyproject.toml       # Dépendances du projet
├── .env.example         # Variables d'environnement
└── README.md
```

## Fonctionnement

### 1. Agent simple

Le fichier `agent_simple.py` implémente un agent conversationnel utilisant un outil simulant une recherche documentaire (RAG). Ce premier exemple permet d'observer le fonctionnement d'un graphe LangGraph dans Studio.

### 2. Système multi-agents

Le fichier `multi_agents.py` présente une architecture hiérarchique composée d'un agent principal et de plusieurs sous-agents spécialisés. Chaque sous-agent est invoqué comme un outil afin de résoudre une partie de la tâche.

## Prérequis

- Python 3.10 ou supérieur
- uv
- Ollama avec un modèle compatible (ex. `llama3.2:3b`)
- Une clé API LangSmith (pour LangGraph Studio)

## Installation

```bash
uv sync
cp .env.example .env
```

Compléter ensuite le fichier `.env` avec votre clé `LANGSMITH_API_KEY`.

## Exécution

### Lancer LangGraph Studio

```bash
uv run --active langgraph dev
```

### Tester l'agent simple

```bash
uv run agent_simple.py
```

### Tester le système multi-agents

```bash
uv run multi_agents.py
```

## Technologies utilisées

- LangGraph
- LangChain
- LangSmith
- Ollama
- Python

## Références

Ce projet a été réalisé dans le cadre du TP « LangGraph Studio & Multi-Agents » du module IA Agentique. L'implémentation suit les objectifs définis dans l'énoncé tout en proposant une organisation claire des fichiers du projet.

## Auteur

Achraf Tani
Master IIBDCC – ENSET Mohammedia
