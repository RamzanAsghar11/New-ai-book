"""
Qdrant service for handling vector database operations with user filtering.
"""
from typing import Optional, List, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.http import models
import os
from datetime import datetime


class QdrantService:
    """Service for handling Qdrant vector database operations with user-specific filtering."""

    def __init__(self):
        self.qdrant_url = os.getenv("QDRANT_URL", "http://localhost:6333")
        self.qdrant_api_key = os.getenv("QDRANT_API_KEY")

        # Initialize Qdrant client
        if self.qdrant_api_key:
            self.client = QdrantClient(
                url=self.qdrant_url,
                api_key=self.qdrant_api_key
            )
        else:
            self.client = QdrantClient(url=self.qdrant_url)

    async def search_with_user_filter(
        self,
        collection_name: str,
        query_vector: List[float],
        user_id: Optional[str] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Perform a search with user-specific filtering.

        If user_id is provided, only return points that belong to the user or are public (user_id is null).
        If user_id is None, only return public points.
        """
        # Create a filter to ensure user isolation
        conditions = []

        if user_id is not None:
            # User is authenticated - allow access to their content and public content
            conditions.append(
                models.FieldCondition(
                    key="user_id",
                    match=models.MatchValue(value=user_id)
                )
            )
            # Also include public content (where user_id is null or not set)
            conditions.append(
                models.IsNullCondition(is_null=models.PayloadField(keyword="user_id"))
            )
        else:
            # User is not authenticated - only allow access to public content
            conditions.append(
                models.IsNullCondition(is_null=models.PayloadField(keyword="user_id"))
            )

        # Create the filter with OR condition to match either user-specific or public content
        query_filter = models.Filter(
            should=conditions
        )

        # Perform the search with the filter
        search_results = self.client.search(
            collection_name=collection_name,
            query_vector=query_vector,
            query_filter=query_filter,
            limit=limit
        )

        # Convert results to a more usable format
        results = []
        for result in search_results:
            results.append({
                "id": result.id,
                "payload": result.payload,
                "score": result.score,
                "vector": result.vector
            })

        return results

    async def upsert_with_user_metadata(
        self,
        collection_name: str,
        point_id: str,
        vector: List[float],
        payload: Dict[str, Any],
        user_id: Optional[str] = None
    ) -> bool:
        """
        Insert or update a point with user-specific metadata.

        If user_id is provided, associate the point with the user.
        If user_id is None, the point is public.
        """
        # Add user_id to payload for access control
        updated_payload = payload.copy()
        if user_id:
            updated_payload["user_id"] = user_id
        else:
            # For public content, explicitly set user_id to null or omit it
            updated_payload["user_id"] = None

        updated_payload["created_at"] = datetime.now().isoformat()

        try:
            self.client.upsert(
                collection_name=collection_name,
                points=[
                    models.PointStruct(
                        id=point_id,
                        vector=vector,
                        payload=updated_payload
                    )
                ]
            )
            return True
        except Exception as e:
            print(f"Error upserting point: {e}")
            return False

    async def create_collection_with_config(self, collection_name: str) -> bool:
        """
        Create a collection with appropriate configuration for user-specific content.
        """
        try:
            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE)  # Assuming OpenAI embeddings
            )

            # Create a payload index for user_id to optimize queries
            self.client.create_payload_index(
                collection_name=collection_name,
                field_name="user_id",
                field_schema=models.PayloadSchemaType.KEYWORD
            )

            return True
        except Exception as e:
            print(f"Error creating collection: {e}")
            return False


# Global instance
qdrant_service = QdrantService()