from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
from dotenv import load_dotenv
from app.middleware.error_handler import register_error_handlers
from app.utils.logging_config import logger

# Load environment variables
load_dotenv()

# Create FastAPI app instance
app = FastAPI(
    title="RAG Chatbot API",
    description="API for Retrieval-Augmented Generation chatbot for PhysicalAI & Humanoid Robotics textbook",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register error handlers
register_error_handlers(app)

# Include API routes
from app.api import chat, health, index, status
app.include_router(chat.router, prefix="/api", tags=["chat"])
app.include_router(health.router, tags=["health"])
app.include_router(index.router, prefix="/api", tags=["index"])
app.include_router(status.router, prefix="/api", tags=["status"])

# app/main.py file mein yeh code, app.include_router ke baad add karein.

@app.get("/", tags=["root"])
def read_root():
    """
    Root endpoint to confirm server is running.
    """
    return {
        "title": app.title,
        "version": app.version,
        "status": "Server is up and running!",
        "message": "Use /api/chat endpoint for RAG queries."
    }

if __name__ == "__main__":
    port = int(os.getenv("BACKEND_PORT", 8000))
    host = os.getenv("BACKEND_HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)