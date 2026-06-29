# Personal Chef AI Agent

## Overview

This project implements an AI cooking assistant using LangGraph and LangChain. The agent recommends recipes based on the user's available ingredients while remembering preferences and using both a local knowledge base (RAG) and Web Search when needed.

## Demo

The following screenshot shows the Personal Chef AI Agent generating a recipe recommendation based on the user's preferences and available ingredients.

![Personal Chef AI Agent Demo](docs/demo.png)

## Features

- Personalized recipe recommendations
- User preference memory
- Local recipe retrieval (RAG)
- Web search fallback
- Dietary restriction support

## Technologies

- Python
- LangGraph
- LangChain
- Ollama (Llama 3.2)
- ChromaDB
- HuggingFace Embeddings
- Tavily Search

## Project Structure

```
chef_agent.py      Main agent
recipes.txt        Local recipe database
README.md
pyproject.toml
.env
```

## System Prompt

The system prompt was improved to guide the agent through the following reasoning process:

1. Retrieve user preferences.
2. Analyze available ingredients.
3. Search the local recipe database.
4. Use Web Search only if necessary.
5. Recommend suitable recipes.
6. Explain the recommendation.
7. Suggest ingredient substitutions when needed.
8. Respect dietary restrictions and allergies.

## How to Run

Install dependencies:

```bash
uv sync
```

Download the model:

```bash
ollama pull llama3.2:3b
```

Run the project:

```bash
uv run --active python chef_agent.py
```

## Example

**User**

```
I am vegetarian.
```

**Assistant**

```
Preference saved.
```

**User**

```
I have tomatoes, garlic and basil.
```

**Assistant**

```
Based on your ingredients and preferences, I recommend Pasta Pomodoro.
```
