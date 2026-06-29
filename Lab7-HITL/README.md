
# Lab 7 – Human in the Loop avec LangGraph

## Présentation

Ce laboratoire illustre le concept **Human in the Loop (HITL)** avec LangGraph. L'objectif est de construire un agent capable d'interrompre son exécution lorsqu'une action sensible nécessite une validation humaine. Cette approche est couramment utilisée pour sécuriser les opérations critiques tout en conservant les capacités d'automatisation des agents IA.

## Objectifs du TP

- Comprendre le mécanisme `interrupt()` proposé par LangGraph.
- Suspendre l'exécution d'un agent avant une action importante.
- Reprendre l'exécution grâce à `Command(resume=...)`.
- Expérimenter différents scénarios de validation humaine.

## Contenu du projet

```
agent_hitl.py        Implémentation complète de l'agent HITL
pyproject.toml       Dépendances du projet
.env.example         Variables d'environnement à configurer
.gitignore           Fichiers ignorés par Git
```

Le fichier `agent_hitl.py` regroupe les différentes étapes demandées dans le TP : création des outils, définition de l'état de l'agent, interruption, puis reprise de l'exécution après une décision humaine.

## Fonctionnement

Le scénario simulé est celui d'un assistant chargé de répondre à un e-mail.

1. L'agent lit le contenu du message.
2. Il génère automatiquement une réponse.
3. Avant l'envoi, l'exécution est interrompue avec `interrupt()`.
4. Une décision humaine est fournie :
   - **Approve** : le message est envoyé.
   - **Reject** : l'envoi est annulé.
   - **Edit** : le contenu est modifié avant l'envoi.
5. L'agent reprend ensuite son exécution grâce à `Command(resume=...)`.

Cette séparation entre génération automatique et validation humaine permet de conserver un contrôle sur les actions réalisées par l'agent.

## Installation

Créer l'environnement puis installer les dépendances :

```bash
uv sync
```

Configurer ensuite le fichier `.env` si nécessaire.

## Exécution

```bash
uv run python agent_hitl.py
```

ou

```bash
python agent_hitl.py
```

## Technologies

- Python
- LangGraph
- LangChain
- Ollama
- ChatOllama

## Auteur

Achraf Tani

Master Ingénierie Informatique, Big Data & Cloud Computing (IIBDCC)
