
# Lab 8 — Workflows avec LangGraph

## Présentation

Ce laboratoire explore les principaux mécanismes de **LangGraph** pour construire des workflows d'agents IA. L'objectif est de comprendre comment modéliser un processus sous forme de graphe, gérer un état partagé et contrôler le flux d'exécution grâce aux transitions, conditions et boucles.

Contrairement aux laboratoires précédents, ce TP se concentre sur la conception de workflows plutôt que sur la génération de réponses par un agent.

## Contenu du projet

Le projet est composé de plusieurs exemples indépendants illustrant progressivement les fonctionnalités de LangGraph :

- **hello_graph.py** : création d'un premier graphe minimal.
- **workflows/two_step_workflow.py** : workflow séquentiel composé de deux étapes.
- **reducers_demo.py** : utilisation des reducers pour fusionner les données du State.
- **message_state.py** : gestion de l'historique conversationnel avec `MessagesState`.
- **conditional_workflow.py** : routage conditionnel selon l'état courant.
- **workflow_loop.py** : implémentation d'une boucle dans un workflow et génération du graphe.

## Objectifs pédagogiques

- Comprendre la structure d'un `StateGraph`.
- Définir des nœuds et des transitions.
- Manipuler le State partagé entre les étapes.
- Utiliser les reducers pour agréger les données.
- Créer des branches conditionnelles.
- Construire des workflows itératifs.

## Installation

```bash
uv sync
```

ou

```bash
pip install -e .
```

## Exécution

Chaque exemple peut être exécuté séparément :

```bash
python hello_graph.py
python reducers_demo.py
python message_state.py
python conditional_workflow.py
python workflow_loop.py
python workflows/two_step_workflow.py
```

## Technologies

- Python
- LangGraph
- LangChain
- Ollama

## Auteur

**Achraf Tani**

Master Ingénierie Informatique, Big Data & Cloud Computing (IIBDCC)  
ENSET Mohammedia
