# Chef Personnel IA

## Présentation

Chef Personnel IA est un agent intelligent développé avec **LangChain**, **LangGraph** et **Ollama**.

Son objectif est d'aider un utilisateur à préparer des plats à partir des ingrédients disponibles dans son réfrigérateur. L'agent est capable de mémoriser les préférences de l'utilisateur, d'utiliser une recherche Web lorsque cela est nécessaire et de proposer des recettes adaptées.

Ce projet a été réalisé dans le cadre du TP du module **Agentic AI**.

---

# Fonctionnalités

* Proposition de recettes à partir des ingrédients disponibles
* Mémorisation des préférences de l'utilisateur
* Recherche Web avec Tavily lorsque nécessaire
* Substitution d'ingrédients
* Conversation interactive
* Exécution locale avec Ollama

---

# Technologies utilisées

* Python
* LangChain
* LangGraph
* Ollama
* Tavily Search API
* python-dotenv

---

# Structure du projet

```text
lab2-chef-personnel-agent/
│
├── screenshots/
│   ├── demo1-preferences.png
│   ├── demo2-memory.png
│   ├── demo3-recipe.png
│   └── demo4-web-search.png
│
├── agent.py
├── config.py
├── main.py
├── memory.py
├── prompts.py
├── tools.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# Installation

## 1. Cloner le projet

```bash
git clone https://github.com/AchrafTani/AI-Agentic-IIBDCC.git

cd AI-Agentic-IIBDCC/Lab2-chef-personnel-agent
```

---

## 2. Créer un environnement virtuel

Avec **uv** (recommandé)

```bash
uv venv
```

Activation sous Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

Activation sous Linux / macOS

```bash
source .venv/bin/activate
```

---

## 3. Installer les dépendances

```bash
uv pip install -r requirements.txt
```

ou

```bash
pip install -r requirements.txt
```

---

## 4. Installer le modèle Ollama

Télécharger le modèle utilisé :

```bash
ollama pull llama3.2:3b
```

Lancer Ollama :

```bash
ollama serve
```

---

## 5. Configurer les variables d'environnement

Créer un fichier `.env` à la racine du projet.

```env
TAVILY_API_KEY=votre_cle_api
```

---

## 6. Exécuter le projet

```bash
python main.py
```

---

# Démonstration

## Démonstration 1 – Préférences utilisateur

L'utilisateur indique son régime alimentaire ainsi que ses préférences culinaires. L'agent mémorise ces informations afin de les prendre en compte lors des prochaines recommandations.

![Préférences](screenshots/demo1-preferences.png)

---

## Démonstration 2 – Mémoire

L'utilisateur ajoute une nouvelle préférence concernant le temps de préparation des repas. L'agent confirme que cette information est mémorisée.

![Mémoire](screenshots/demo2-memory.png)

---

## Démonstration 3 – Proposition de recettes

À partir des ingrédients disponibles et des préférences mémorisées, l'agent propose une ou plusieurs recettes adaptées.

![Recettes](screenshots/demo3-recipe.png)

---

## Démonstration 4 – Recherche Web

Lorsque la demande nécessite une information externe, l'agent utilise l'outil de recherche Web afin de compléter ses connaissances avant de répondre.

![Recherche Web](screenshots/demo4-web-search.png)

---

# Auteur

**Achraf Tani**

Master Ingénierie Informatique, Big Data et Cloud Computing

ENSET Mohammedia
