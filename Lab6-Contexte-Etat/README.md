# Lab 6 – Gestion du contexte et de l'état d'un agent IA

## Présentation

Ce laboratoire a pour objectif d'étudier deux notions essentielles lors de la conception d'agents intelligents avec LangGraph :

- **Le contexte (Context)** : informations fournies avant l'exécution d'un agent et disponibles uniquement durant l'appel courant.
- **L'état (State)** : informations qui évoluent au fil des échanges et peuvent être conservées entre plusieurs interactions.

Le projet est composé de deux exemples indépendants permettant d'observer clairement le comportement de ces deux mécanismes.

## Structure du projet

```
Lab6-Contexte-Etat/
├── agent_context.py      # Utilisation du contexte d'exécution
├── agent_state.py        # Gestion d'un état persistant
├── pyproject.toml
├── .env.example
├── .gitignore
└── README.md
```

## Technologies

- Python 3.10+
- LangChain
- LangGraph
- Ollama
- uv

## Installation

```bash
uv sync
```

Configurer ensuite le fichier `.env` selon votre environnement.

## Exécution

### Exemple 1 : Contexte

```bash
uv run python agent_context.py
```

Cet exemple montre comment transmettre un profil utilisateur (nom, abonnement, langue...) à l'agent via un contexte immuable.

### Exemple 2 : État

```bash
uv run python agent_state.py
```

Cet exemple illustre la conservation d'informations entre plusieurs messages grâce à un état persistant.

## Différence entre contexte et état

| Contexte | État |
|----------|------|
| Fourni avant l'exécution | Mis à jour pendant la conversation |
| Immuable durant un appel | Évolutif |
| Non conservé automatiquement | Persisté via LangGraph |
| Sert à personnaliser une exécution | Sert à mémoriser des informations |

## Fichiers principaux

- **agent_context.py** : démontre l'utilisation de `context_schema` et l'accès au contexte via des outils.
- **agent_state.py** : montre comment mémoriser puis relire des informations grâce au mécanisme d'état de LangGraph.

## Objectifs pédagogiques

- Comprendre la différence entre contexte et état.
- Manipuler les outils LangGraph.
- Créer des agents capables de personnaliser leurs réponses.
- Mettre en œuvre une mémoire persistante simple.

## Auteur

Projet réalisé par **Achraf Tani** dans le cadre du module **AI Agentic – Master IIBDCC (ENSET Mohammedia)**.
