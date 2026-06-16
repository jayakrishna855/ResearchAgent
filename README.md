# Patent Research Agent

An agentic RAG system for patent research, built with CrewAI, local LLMs via Ollama, and OpenSearch vector search. Multiple AI agents collaborate to retrieve, analyze, and forecast trends in patent data.

## Features

- **Multi-agent analysis** — Research Director, Patent Retriever, Data Analyst, and Innovation Forecaster agents collaborate via CrewAI
- **Hybrid search** — keyword, semantic, and hybrid search over patent abstracts using OpenSearch `knn_vector` embeddings
- **Local LLMs** — runs entirely on local models served by Ollama (no external API calls for inference)
- **Patent data ingestion** — loads patent JSON data, generates embeddings, and indexes into OpenSearch

## Tech Stack

- Python, CrewAI, LangChain
- Ollama (local LLM + embedding models)
- OpenSearch + OpenSearch Dashboards (Docker)

## Setup

### 1. Start OpenSearch and Ollama

```bash
docker-compose up -d
docker run -d --name ollama -p 11434:11434 -v ollama:/root/.ollama ollama/ollama
```

### 2. Pull models

```bash
docker exec -it ollama ollama pull llama3
docker exec -it ollama ollama pull nomic-embed-text
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment

Create a `.env` file:

```
SERPAPI_API_KEY=your_key_here
```

## Usage

**Ingest patent data into OpenSearch:**

```bash
python ingestion.py
```

**Run the interactive agent:**

```bash
python agentic_rag.py
```

This launches a menu to run a full patent trend analysis, search patents, or explore data interactively.

## Project Structure

| File | Purpose |
|------|---------|
| `agentic_rag.py` | Main interactive entry point |
| `patent_crew.py` | CrewAI agent and task definitions |
| `patent_search_tools.py` | Keyword, semantic, and hybrid search functions |
| `embedding.py` | Embedding generation via Ollama |
| `opensearch_client.py` | OpenSearch client and index setup |
| `ingestion.py` | Patent data loading and indexing pipeline |
| `kb_collector.py` | Knowledge base / patent data collection |
