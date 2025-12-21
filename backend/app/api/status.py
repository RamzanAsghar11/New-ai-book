from fastapi import APIRouter
from app.models.content import StatusResponse
from app.schemas.response import StatusResponseSchema, APIResponse
from app.database.qdrant_client import qdrant_client
from app.config import settings
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/status", response_model=StatusResponseSchema)
async def get_status():
    """
    Implement GET /api/status endpoint for indexing status (T027)
    Create indexing status tracking functionality (T028)
    Implement content availability reporting (T029)
    """
    try:
        # Get collection info
        collection_info = qdrant_client.get_collection(settings.qdrant_collection_name)

        # Extract relevant information
        total_documents = collection_info.points_count

        # For last indexed, we'll look at a sample point's payload if available
        last_indexed = None
        if total_documents > 0:
            # Get a sample point to check if indexed_at exists in payload
            try:
                scroll_result = qdrant_client.scroll(
                    collection_name=settings.qdrant_collection_name,
                    limit=1,
                    with_payload=True
                )
                points, next_page = scroll_result
                if points:
                    sample_point = points[0]  # Get the first point
                    if "indexed_at" in sample_point.payload:
                        indexed_at_str = sample_point.payload["indexed_at"]
                        # Handle potential timezone info in ISO format
                        if indexed_at_str.endswith('Z'):
                            indexed_at_str = indexed_at_str[:-1] + '+00:00'
                        # Remove timezone info if present to avoid parsing issues
                        if '+' in indexed_at_str or indexed_at_str.endswith('Z'):
                            # Just take the datetime part without timezone for simplicity
                            indexed_at_str = indexed_at_str.replace('+00:00', '').replace('Z', '')
                        last_indexed = datetime.fromisoformat(indexed_at_str)
            except Exception as e:
                # If we can't get the last indexed time, leave it as None
                logger.warning(f"Could not retrieve last indexed time: {e}")
                pass

        status_response = StatusResponseSchema(
            status="available",
            collection_name=settings.qdrant_collection_name,
            total_documents=total_documents,
            last_indexed=last_indexed,
            health=True,
            details={
                "vector_size": collection_info.config.params.vectors.size if collection_info.config and collection_info.config.params and collection_info.config.params.vectors else None,
                "indexed_points": total_documents
            }
        )

        return status_response

    except Exception as e:
        logger.error(f"Error getting status: {e}")
        return StatusResponseSchema(
            status="error",
            collection_name=settings.qdrant_collection_name,
            total_documents=0,
            health=False,
            details={"error": str(e)}
        )