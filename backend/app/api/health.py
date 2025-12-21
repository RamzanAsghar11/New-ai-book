from fastapi import APIRouter
from app.schemas.response import HealthResponse, APIResponse
from app.database.qdrant_client import qdrant_client, collection_initialized
from app.config import settings
import time
from datetime import datetime

router = APIRouter()
start_time = time.time()

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Implement GET /health endpoint for service monitoring (T026)
    """
    uptime = time.time() - start_time

    # Check if we can connect to Qdrant
    try:
        qdrant_client.get_collections()
        db_healthy = True
    except Exception:
        db_healthy = False

    status = "healthy" if db_healthy and collection_initialized else "unhealthy"

    return HealthResponse(
        status=status,
        uptime=f"{uptime:.2f}s",
        version="1.0.0"
    )

@router.get("/status", response_model=APIResponse)
async def api_status():
    """
    Basic API status endpoint
    """
    return APIResponse(
        success=True,
        message="API is running",
        data={
            "status": "running",
            "timestamp": datetime.now(),
            "version": "1.0.0"
        }
    )