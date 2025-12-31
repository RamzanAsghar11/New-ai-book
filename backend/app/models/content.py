from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import datetime


class ContentChunk(BaseModel):
    """
    Model for content chunks stored in the database
    """
    id: Optional[str] = None
    content: str
    source: str
    embedding: Optional[List[float]] = None
    created_at: datetime = datetime.now()
    updated_at: Optional[datetime] = None


class QueryRequest(BaseModel):
    """
    Model for chat query requests
    """
    query: str
    top_k: int = 5  # Number of similar chunks to retrieve
    history: Optional[List[Dict[str, str]]] = []
    threshold: float = 0.5  # Minimum similarity threshold
    language: str = "en"  # Language for response (default: English)


class QueryResponse(BaseModel):
    """
    Model for chat query responses
    """
    query: str
    response: str
    sources: List[str] = []
    timestamp: datetime = datetime.now()


class IndexingResponse(BaseModel):
    """
    Model for indexing responses
    """
    status: str
    message: str
    processed_count: int = 0
    error_count: int = 0


class StatusResponse(BaseModel):
    """
    Model for status responses
    """
    status: str
    collection_name: str
    total_documents: int
    last_indexed: Optional[datetime] = None
    health: bool = True