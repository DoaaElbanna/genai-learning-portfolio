# Technical Tutor

## About the Project

Technical Tutor is a simple Generative AI application that answers technical questions using a local Large Language Model (LLM) through Ollama.

The user enters a technical question, and the model generates a clear explanation.

## Features

* Answer technical questions
* Beginner-friendly explanations
* Runs locally using Ollama
* Uses the OpenAI-compatible API

## Technologies

* Python
* Ollama
* Qwen 2.5 7B
* OpenAI Python SDK

## Example

**Question**

What is a token in an LLM?

**Answer**

A token is the basic unit of text processed by a language model.

## How to Run

1. Install Ollama
2. Download the model:

```bash
ollama pull qwen2.5:7b
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python technical_tutor.py
```


## Author

Doaa Elbanna
