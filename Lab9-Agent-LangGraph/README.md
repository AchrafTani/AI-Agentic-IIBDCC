
# Lab 9 - Agent avec LangGraph

## Présentation

Ce laboratoire met en œuvre un agent LangGraph complet en combinant plusieurs notions étudiées précédemment : intégration d'outils, orchestration par graphe, Human in the Loop (HITL), sauvegarde de l'état et reprise d'exécution.

L'objectif n'est pas uniquement de faire dialoguer un LLM avec des outils, mais de comprendre comment LangGraph pilote les différentes étapes d'un workflow agentique.

## Structure du projet

```text
tools_setup.py       Configuration du modèle et des outils
agent_node.py        Agent LangGraph avec ToolNode
hitl_workflow.py     Exemple de Human in the Loop
tp_advanced_agent.py Agent complet avec checkpoints et fork
```

## Partie 1 – Configuration des outils

Le module `tools_setup.py` déclare plusieurs fonctions décorées avec `@tool`. Elles sont ensuite associées au modèle grâce à `bind_tools()`. Ainsi, lorsque le LLM estime qu'un calcul est nécessaire, il ne répond pas directement : il génère un `tool_call` qui sera exécuté par LangGraph.

## Partie 2 – Agent LangGraph

Le fichier `agent_node.py` construit un `StateGraph` dont le nœud principal interroge le modèle (`llm_call`). Si la réponse contient un appel d'outil, le workflow est redirigé vers `ToolNode`. Après exécution, le résultat est renvoyé au modèle afin qu'il formule une réponse finale.

Cette boucle montre clairement la séparation entre le raisonnement du LLM et l'exécution réelle des outils.

## Partie 3 – Human in the Loop

`hitl_workflow.py` illustre l'utilisation de `interrupt()` pour suspendre volontairement le workflow. L'exécution reprend ensuite avec `Command(resume=...)`. Ce mécanisme permet d'introduire une validation humaine avant de poursuivre le traitement.

## Partie 4 – Agent avancé

Le dernier module combine les concepts précédents :
- utilisation des outils ;
- validation avant exécution ;
- sauvegarde automatique des checkpoints ;
- consultation de l'historique ;
- reprise depuis un état antérieur (fork).

L'utilisation de `get_state_history()` et `update_state()` montre qu'il est possible de relancer un agent depuis un ancien point d'exécution sans recommencer tout le workflow.

## Installation

```bash
uv sync
```

## Exécution

```bash
uv run --active python tp_advanced_agent.py
```

## Concepts étudiés

- LangGraph
- StateGraph
- ToolNode
- Human in the Loop
- interrupt / resume
- Checkpointing
- Fork d'exécution

## Auteur

Achraf Tani

Master Ingénierie Informatique, Big Data & Cloud Computing (IIBDCC)
