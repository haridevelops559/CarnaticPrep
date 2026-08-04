# 🎼 CarnaticPrep: Adaptive Hybrid Retrieval-Augmented Knowledge System

> A domain-specific Retrieval-Augmented Generation (RAG) system for Carnatic Music that combines structured and unstructured knowledge sources using adaptive retrieval, hybrid search, and modular AI pipelines.

---

## Overview

CarnaticPrep is an end-to-end Retrieval-Augmented Generation (RAG) system designed to answer domain-specific questions on Carnatic music by integrating information from heterogeneous data sources, including PDF documents and structured CSV tables.

Rather than relying solely on semantic vector search, the project explores adaptive hybrid retrieval by combining dense embeddings, lexical search, query routing, weighted rank fusion, and CrossEncoder reranking. The system dynamically balances retrieval across multiple corpora before generating grounded responses using a local Large Language Model (LLM).

The project focuses on understanding and implementing the complete retrieval pipeline—from corpus engineering and indexing to retrieval orchestration, reranking, deployment, and observability.

---

# Key Features

- Hybrid Dense + BM25 Retrieval
- Adaptive Query Routing
- Corpus-aware PDF / CSV Retrieval
- Weighted Reciprocal Rank Fusion (RRF)
- CrossEncoder Reranking
- Adaptive Context Selection
- Structure-aware Document Chunking
- Schema-aware CSV Indexing
- ChromaDB Vector Store
- Local LLM Inference using Ollama
- FastAPI REST APIs
- Interactive Swagger Documentation
- Structured Retrieval Logging
- Modular Retrieval Architecture

---

# System Architecture

```text
                     User Query
                          │
                          ▼
               Adaptive Query Router
                          │
          ┌───────────────┴───────────────┐
          │                               │
      PDF Weight                     CSV Weight
          │                               │
          ▼                               ▼

 Dense Retrieval                 Dense Retrieval
      (PDF)                           (CSV)

          │                               │

 BM25 Retrieval                  BM25 Retrieval
      (PDF)                           (CSV)

          └───────────────┬───────────────┘
                          │
                          ▼
          Weighted Reciprocal Rank Fusion
                          │
                          ▼
             CrossEncoder Reranking
                          │
                          ▼
            Adaptive Context Selection
                          │
                          ▼
                 Context Construction
                          │
                          ▼
                 Ollama (Qwen2.5)
                          │
                          ▼
                  Grounded Response
```

---

# Project Pipeline

## 1. Corpus Engineering

The knowledge base consists of heterogeneous sources:

- PDF books
- CSV datasets
- Musical metadata
- Structured lookup tables

Since both corpora differ significantly in structure, separate indexing strategies were implemented.

---

## 2. Structure-aware Chunking

Large PDF documents are segmented into semantically meaningful chunks suitable for embedding generation.

Chunking preserves contextual continuity while improving retrieval granularity.

---

## 3. Schema-aware CSV Processing

CSV datasets originate from multiple heterogeneous tables.

Instead of treating every row identically, schema-aware indexing preserves structural metadata, enabling more accurate retrieval for lookup-style queries.

---

## 4. Dense Retrieval

Semantic retrieval is implemented using Sentence Transformers and ChromaDB.

Dense retrieval captures semantic similarity between the user query and indexed document embeddings.

---

## 5. BM25 Retrieval

Lexical retrieval complements semantic search by handling:

- exact keyword matches
- musical terminology
- rāga names
- composition titles
- structured lookups

Separate BM25 indexes are maintained for PDF and CSV corpora.

---

## 6. Adaptive Query Routing

Incoming queries are analyzed to determine the relative importance of structured and unstructured knowledge.

Examples include:

- Descriptive questions
- Definition lookups
- Comparison queries
- Structured metadata retrieval

The router dynamically assigns retrieval weights to each corpus.

---

## 7. Weighted Reciprocal Rank Fusion

Results from four retrieval pipelines are merged:

- Dense PDF
- Dense CSV
- BM25 PDF
- BM25 CSV

Weighted Reciprocal Rank Fusion combines rankings while respecting adaptive corpus weights.

---

## 8. CrossEncoder Reranking

Candidate documents are reranked using a CrossEncoder model.

Unlike embedding similarity, CrossEncoder jointly encodes the query and document to produce more accurate relevance scores.

---

## 9. Adaptive Context Selection

Instead of returning only the highest ranked documents, the final context is balanced across PDF and CSV sources according to the adaptive routing strategy.

This ensures generated responses utilize both descriptive and structured knowledge whenever appropriate.

---

## 10. Response Generation

The selected context is passed to a locally hosted Qwen2.5 model running through Ollama.

The generator produces grounded responses based on retrieved evidence.

---

# Retrieval Workflow

```text
User Query

      │

      ▼

Adaptive Query Router

      │

      ▼

Dense Retrieval

+

BM25 Retrieval

      │

      ▼

Weighted RRF

      │

      ▼

CrossEncoder

      │

      ▼

Adaptive Context Selection

      │

      ▼

Context Builder

      │

      ▼

Qwen2.5 via Ollama

      │

      ▼

Generated Answer
```

---

# FastAPI Backend

The backend exposes REST APIs for:

- Query processing
- Retrieval orchestration
- Context generation
- Response generation

Interactive API documentation is available through Swagger/OpenAPI.

---

# Repository Structure

```
app/

├── api/
├── context/
├── evaluation/
├── fusion/
├── rag/
├── registry/
├── rerankers/
├── retrievers/
├── storage/
├── workflows/
├── utils/

artifacts/

cache/

data/

scripts/

tests/
```

---

# Technologies

## AI / NLP

- Sentence Transformers
- CrossEncoder
- Ollama
- Qwen2.5

## Retrieval

- ChromaDB
- BM25
- Hybrid Search
- Weighted RRF

## Backend

- FastAPI
- Swagger UI

## Storage

- ChromaDB
- JSON
- CSV

---

# Engineering Concepts Explored

- Retrieval-Augmented Generation
- Dense Semantic Retrieval
- Sparse Lexical Retrieval
- Hybrid Retrieval
- Corpus-aware Retrieval
- Adaptive Query Routing
- Weighted Rank Fusion
- CrossEncoder Reranking
- Context Construction
- Metadata Normalization
- Structure-aware Chunking
- Schema-aware Indexing
- Modular AI Pipelines
- FastAPI Deployment
- Retrieval Logging

---

# Current Limitations

The project currently focuses on retrieval architecture and deployment.

Planned enhancements include:

- Retrieval evaluation (Precision@K, Recall@K, MRR, nDCG)
- RAGAS-based generation evaluation
- Context engineering and compression
- Query expansion techniques
- HyDE retrieval
- Multi-query retrieval
- Corpus cleaning and schema refinement
- Retrieval latency benchmarking
- Prompt optimization
- Hallucination analysis

---

# Future Roadmap

- Schema-aware corpus reconstruction
- Retrieval evaluation framework
- RAGAS integration
- Adaptive context engineering
- Query rewriting
- Parent-child retrieval
- Hybrid caching
- Multi-stage retrieval optimization
- Streaming responses
- Docker deployment
- CI/CD pipeline

---

# Lessons Learned

Through this project, I explored the complete lifecycle of a modern Retrieval-Augmented Generation system—from corpus engineering and indexing to adaptive retrieval, reranking, deployment, and system observability. The iterative implementation highlighted the importance of balancing lexical and semantic search, engineering modular retrieval pipelines, and designing retrieval workflows that can evolve with future evaluation and optimization techniques.
