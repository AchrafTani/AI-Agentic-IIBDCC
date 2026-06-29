# Lab 1 – Prompt Engineering for Multi-Agent Systems

## Introduction

This laboratory introduces the fundamentals of prompt engineering for Large Language Models (LLMs). The objective is to explore how different prompting strategies influence model behavior and to interact with both local and cloud-based language models.

The lab covers tokenization, prompt design, structured outputs, sentiment analysis, and multimodal capabilities such as image generation and image understanding.

---

## Learning Objectives

By completing this laboratory, students should be able to:

- Understand how LLMs process prompts.
- Measure and analyze token usage with Tiktoken.
- Interact with local language models using Ollama.
- Use Groq and OpenAI APIs through LangChain.
- Generate structured JSON responses.
- Perform aspect-based sentiment analysis.
- Generate and describe images using multimodal language models.

---

## Prerequisites

- Python 3.12 or later
- uv
- Jupyter Notebook
- Ollama
- OpenAI API Key
- Groq API Key

---

## Installation

Clone the repository:

```bash
git clone https://github.com/achraftani/Lab1-prompt-engineering.git
cd Lab1-prompt-engineering
```

Create a virtual environment:

```bash
uv venv
```

Activate the environment.

Windows:

```powershell
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install the project dependencies:

```bash
uv sync
```

---

## Environment Variables

Create a `.env` file in the project directory.

Example:

```env
OPENAI_API_KEY=your_openai_api_key
GROQ_API_KEY=your_groq_api_key
```

If you are using Ollama, make sure the local server is running:

```bash
ollama serve
```

Download the required model if it is not already installed:

```bash
ollama pull llama3.2:3b
```

---

## Laboratory Tasks

### 1. Tokenization with Tiktoken

This exercise demonstrates how text is converted into tokens and how token counts vary depending on the input.

Topics include:

- Encoding text
- Counting tokens
- Decoding tokens
- Token cost estimation

---

### 2. Prompting Local Models with Ollama

Interact with a locally hosted LLM using LangChain.

The notebook demonstrates:

- System prompts
- User prompts
- Markdown responses

---

### 3. Prompting Groq Models

Connect to Groq-hosted language models and generate responses using structured prompts.

---

### 4. Prompting OpenAI Models

Interact with OpenAI models using LangChain and experiment with prompt engineering techniques.

---

### 5. Aspect-Based Sentiment Analysis

Create prompts that extract aspects from a laptop review and return the sentiment of each aspect in JSON format.

Example aspects:

- Screen
- Keyboard
- Touchpad

---

### 6. Image Generation

Generate images using multimodal language models from natural language prompts.

---

### 7. Image Description

Analyze an input image by sending it to a vision-enabled language model and generate a textual description.

---

## Running the Notebook

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```
prompt.ipynb
```

Run the notebook cells sequentially.

---

## Technologies

- Python
- LangChain
- OpenAI
- Groq
- Ollama
- Tiktoken
- python-dotenv
- Jupyter Notebook

---

## Notes

- Internet access is required for OpenAI and Groq experiments.
- Ollama requires a locally installed model.
- API keys should be stored in a `.env` file and never committed to GitHub.
- The notebook should be executed sequentially to reproduce the experiments.

---

## References

- LangChain Documentation
- OpenAI API Documentation
- Groq Documentation
- Ollama Documentation
- Tiktoken Documentation

---

## Course Information

Module: AI Agentic

Laboratory: Prompt Engineering for Multi-Agent Systems

Master's Program: Big Data and Cloud Computing
