from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class APIResponse(BaseModel):
    """
    Generic API response schema
    """
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    timestamp: datetime = datetime.now()


class ChatResponse(BaseModel):
    """
    Chat response schema
    """
    query: str
    response: str
    sources: List[str] = []
    confidence: Optional[float] = None
    timestamp: datetime = datetime.now()


class HealthResponse(BaseModel):
    """
    Health check response schema
    """
    status: str
    timestamp: datetime = datetime.now()
    version: str = "1.0.0"
    uptime: Optional[str] = None


class StatusResponseSchema(BaseModel):
    """
    System status response schema
    """
    status: str
    collection_name: str
    total_documents: int
    last_indexed: Optional[datetime] = None
    health: bool = True
    details: Optional[Dict[str, Any]] = None