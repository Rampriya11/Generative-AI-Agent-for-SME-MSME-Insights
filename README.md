# Generative AI Agent for SME/MSME Business Insights

This project builds a Generative AI Agent to provide business insights for SME/MSME owners using RAG and LangChain.

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Ensure Ollama is installed and running with Llama-3 model:
   ollama pull llama3

3. Run data ingestion to embed and store data in ChromaDB:
   python src/data_ingestion.py

4. Launch the Gradio chatbot interface:
   python src/app.py

## Sample Queries

- What was the profit in May 2023?
- Suggest 2 strategies to improve profits in June 2023.
- Summarize business performance in Q1 2023.

## Technical Stack

- LLM: Llama-3 via Ollama
- Agent Framework: LangChain
- Vector Database: ChromaDB
- Embeddings: sentence-transformers/all-MiniLM-L6-v2
- Frontend: Gradio ChatInterface

## Features

- RAG-based question answering on sales & expenses
- Financial summaries (profit/loss, trends)
- Business strategy suggestions (cost savings, inventory, sales growth)
- Chat-based UI for interactive queries
- Optimized for fast responses
