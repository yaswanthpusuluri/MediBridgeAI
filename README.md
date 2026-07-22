# MediBridge AI: Enterprise Healthcare Intelligence Platform

Enterprise AI-powered healthcare platform built with Python, FastAPI, LangGraph, Enterprise RAG, PostgreSQL, and ChromaDB. It features multi-agent workflows for intelligent patient support, medical report understanding, hospital knowledge retrieval, and appointment management with role-based authentication.

## Features
- **FastAPI Backend**: Fast, asynchronous, RESTful API.
- **LangGraph Multi-Agent**: intelligent routing of queries to specialized agents.
- **Enterprise RAG**: ChromaDB and HuggingFace embeddings for hospital knowledge.
- **PostgreSQL**: Robust data storage using SQLAlchemy.
- **Role-Based Auth**: Secure JWT-based authentication for Admin, Doctor, and Patient roles.
- **Groq API Integration**: Fast LLM inference using Llama 3 models on Groq.

## Getting Started

1. Clone the repository.
2. Set up your `.env` file or export the variable `GROQ_API_KEY`.
3. Run `docker-compose up --build`.
4. The API will be available at `http://localhost:8000`.
5. Check out the Swagger UI at `http://localhost:8000/docs` to test the endpoints.

## Project Structure
- `app/api`: FastAPI endpoints and authentication.
- `app/agents`: LangGraph multi-agent setup and individual agents.
- `app/database`: PostgreSQL models and connection.
- `app/rag`: ChromaDB setup and document processing.
- `tests`: Pytest suite for API, Agents, and RAG.

## Testing
To run tests locally:
```bash
pip install -r requirements.txt
pytest tests/
```
