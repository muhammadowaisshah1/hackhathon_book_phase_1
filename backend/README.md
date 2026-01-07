# Physical AI & Humanoid Robotics Textbook - Backend

This is the backend API for the Physical AI & Humanoid Robotics Textbook project. It provides a REST API for textbook content, a RAG (Retrieval-Augmented Generation) chatbot, and user management.

## Features

- REST API for textbook content (chapters, modules, code repositories)
- RAG chatbot for Q&A about textbook content
- User management and progress tracking
- Integration with Qdrant vector database for semantic search
- Integration with OpenAI for content generation

## Tech Stack

- Python 3.10+
- FastAPI
- Qdrant vector database
- OpenAI API
- Better-Auth for authentication
- Docker for containerization

## Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```
4. Run the application:
   ```bash
   uvicorn src.main:app --reload
   ```

## Docker Setup

To run with Docker:

```bash
docker-compose up --build
```

## API Documentation

API documentation is available at `/docs` when the application is running.

## Project Structure

```
backend/
├── src/
│   ├── main.py          # FastAPI application entry point
│   ├── models/          # Data models
│   ├── services/        # Business logic
│   ├── routers/         # API endpoints
│   └── utils/           # Utility functions
├── tests/               # Backend tests
├── requirements.txt     # Python dependencies
└── embeddings/          # Vector embeddings of textbook content
```