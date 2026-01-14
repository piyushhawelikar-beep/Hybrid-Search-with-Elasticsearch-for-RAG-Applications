# Hybrid Search with Elasticsearch for RAG Applications

This repository demonstrates a simple Retrieval-Augmented Generation (RAG) pipeline
using Elasticsearch hybrid search (BM25 + vector similarity).

## Architecture
User Query → Embedding Model → Elasticsearch (BM25 + Vector Search) → Top-K Documents → LLM (RAG)

## Tech Stack
- Elasticsearch 8.x
- Python
- Vector embeddings

## Purpose
This project is created for Elastic Blogathon 2026 under the theme "Vectorized Thinking".
