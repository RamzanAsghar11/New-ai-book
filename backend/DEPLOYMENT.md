# Deployment Guide for RAG Chatbot Backend

## Environment Variables

All required environment variables are documented in the `.env.example` file:

```env
QDRANT_URL=your-qdrant-url-here
QDRANT_API_KEY=your-qdrant-api-key-if-required
COHERE_API_KEY=your-cohere-api-key-here
OPENAI_API_KEY=your-openai-api-key-here
QDRANT_COLLECTION_NAME=rag_chatbot_content
BACKEND_PORT=8000
BACKEND_HOST=0.0.0.0
```

## Production Build Configuration

For production deployment, consider the following:

### 1. Security Headers
The application includes CORS middleware configured to allow all origins by default. For production, update this in `app/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Replace with your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 2. Performance Optimization
- Use a production ASGI server like Gunicorn instead of Uvicorn's development server
- Configure multiple workers based on your server's CPU count
- Enable compression for API responses

### 3. Logging and Monitoring
- The application creates log files in the `logs/` directory
- Monitor application logs for errors and performance issues
- Consider integrating with external monitoring solutions

## Docker Deployment

Create a `Dockerfile` for containerized deployment:

```Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Health Checks

The application provides health check endpoints:
- `GET /health` - Basic health status
- `GET /api/status` - Detailed system status including vector database connection

## Scaling Considerations

- The application can be scaled horizontally
- Ensure all instances connect to the same Qdrant database
- Consider implementing a load balancer for multiple instances

## Content Indexing

Before going live, ensure content is indexed:
1. Make sure your documentation is available in the expected location
2. Call `POST /api/index` to index all content
3. Verify indexing status with `GET /api/status`

## Error Handling

The application includes comprehensive error handling:
- All API endpoints return structured error responses
- Database connection issues are handled gracefully
- API key validation failures return appropriate error codes

## Backup and Recovery

- Regularly backup your Qdrant vector database
- The application state is primarily stored in the vector database
- In case of failure, reindex content using the `/api/index` endpoint