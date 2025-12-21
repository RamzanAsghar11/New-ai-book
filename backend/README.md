# RAG Chatbot Backend

This is the backend implementation for the RAG (Retrieval-Augmented Generation) chatbot for the PhysicalAI & Humanoid Robotics textbook website.

## Features

- FastAPI-based REST API for chat interactions
- Qdrant vector database for content storage and retrieval
- Cohere API for generating embeddings
- OpenAI API for response generation
- Content indexing from Docusaurus documentation
- Health and status monitoring endpoints

## Architecture

The backend is organized into the following modules:

- `app/main.py` - Main FastAPI application
- `app/config.py` - Configuration management
- `app/database/` - Database connections and operations
- `app/models/` - Pydantic models for data validation
- `app/schemas/` - API response schemas
- `app/api/` - API route definitions
- `app/utils/` - Utility functions
- `app/middleware/` - Error handling and other middleware

## Prerequisites

- Python 3.9+
- Qdrant vector database (running locally or remotely)
- Cohere API key
- OpenAI API key

## Setup

1. **Clone the repository** (if not already done)

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Copy the example environment file and update with your values:
   ```bash
   cp .env.example .env
   # Edit .env with your actual API keys and configuration
   ```

5. **Start Qdrant database** (if running locally):
   ```bash
   # Using Docker
   docker run -p 6333:6333 -p 6334:6334 \
     -v $(pwd)/qdrant_storage:/qdrant/storage:z \
     qdrant/qdrant
   ```

## Running the Application

1. **Start the backend server**:
   ```bash
   uvicorn app.main:app --reload
   ```

2. **The API will be available at**: `http://localhost:8000`

## API Endpoints

- `GET /health` - Health check
- `GET /api/status` - System status
- `POST /api/chat` - Chat query endpoint
- `POST /api/index` - Content indexing endpoint

## Environment Variables

- `QDRANT_URL` - URL for Qdrant vector database
- `QDRANT_API_KEY` - API key for Qdrant (if required)
- `COHERE_API_KEY` - API key for Cohere embedding service
- `OPENAI_API_KEY` - API key for OpenAI service
- `QDRANT_COLLECTION_NAME` - Name of the collection in Qdrant (default: rag_chatbot_content)
- `BACKEND_PORT` - Port for the backend server (default: 8000)
- `BACKEND_HOST` - Host for the backend server (default: 0.0.0.0)

## Indexing Content

To index the textbook content into the vector database:

1. Ensure your Docusaurus documentation is available
2. Call the indexing endpoint:
   ```
   POST /api/index
   ```

This will load content from the docs directory, chunk it appropriately, generate embeddings using Cohere, and store them in Qdrant.

## Testing

Run the basic functionality test:
```bash
python simple_test.py
```

## Frontend Integration

The backend provides a REST API that can be integrated with the Docusaurus frontend. The chat widget should make requests to the `/api/chat` endpoint to get responses based on the textbook content.

## Troubleshooting

- If you get connection errors to Qdrant, ensure the database is running and the URL is correct
- If API calls fail, verify your API keys are correct and have sufficient quota
- Check the logs in the `logs/` directory for detailed error information