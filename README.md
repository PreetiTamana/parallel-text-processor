# Parallel Text Processor

A LangChain project that processes text using parallel chains to extract keywords and generate summaries simultaneously.

## Overview

This project demonstrates how to use LangChain's RunnableParallel to execute multiple chains on the same input and combine their outputs into a structured result.

The application accepts a block of text and performs two tasks at the same time:

* Extract important keywords
* Generate a concise summary

This project introduces parallel workflows, a key concept used in modern AI systems and automation pipelines.

## Features

* Keyword extraction
* Text summarization
* Parallel chain execution
* Local LLM execution with Ollama
* Structured outputs
* RunnableParallel workflow

## Concepts Learned

### Prompt Templates

Create reusable prompts with dynamic inputs.

### ChatOllama

Connect LangChain to a locally running LLM.

### Output Parsers

Convert model responses into clean strings.

### Chains

Build individual workflows using:

PromptTemplate → LLM → OutputParser

### RunnableParallel

Execute multiple chains simultaneously on the same input and combine the results.

## Architecture

Input Text

↓

RunnableParallel

↓

┌──────────────┬──────────────┐
│ Keyword Chain │ Summary Chain │
└──────────────┴──────────────┘

↓

Combined Output

## Example Output

Keywords:
Artificial Intelligence, Healthcare, Diagnosis, Automation

Summary:
AI is improving healthcare through automation and diagnosis.

## Tech Stack

* Python
* LangChain
* Ollama
* Llama 3.2

## Project Structure

parallel-text-processor/

├── main.py

├── requirements.txt

├── .gitignore

└── README.md

## Purpose

This project was built to understand parallel execution in LangChain before moving on to tools, agents, memory, and function calling. It demonstrates how multiple AI tasks can be performed simultaneously on the same input and merged into a single response.

## Future Improvements

* Sentiment analysis chain
* Language detection chain
* Entity extraction chain
* Structured JSON outputs
* User input support through CLI
* Multi-step AI workflows
