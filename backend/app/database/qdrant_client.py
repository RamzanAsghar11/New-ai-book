from qdrant_client import QdrantClient
from qdrant_client.http import models
from app.config import settings
import logging

logger = logging.getLogger(__name__)

# Initialize Qdrant client
qdrant_client = QdrantClient(
    url=settings.qdrant_url,
    api_key=settings.qdrant_api_key,
    prefer_grpc=False  # Set to True if you have gRPC available
)

def initialize_qdrant_collection():
    """
    Initialize the Qdrant collection for storing document embeddings
    """
    try:
        # Check if collection already exists
        collections = qdrant_client.get_collections()
        collection_names = [collection.name for collection in collections.collections]

        if settings.qdrant_collection_name not in collection_names:
            # Create collection with appropriate vector size for Cohere embeddings
            # Cohere embeddings are typically 1024 dimensions
            qdrant_client.create_collection(
                collection_name=settings.qdrant_collection_name,
                vectors_config=models.VectorParams(
                    size=1024,  # Cohere embedding dimension
                    distance=models.Distance.COSINE
                )
            )
            logger.info(f"Created Qdrant collection: {settings.qdrant_collection_name}")
        else:
            logger.info(f"Qdrant collection {settings.qdrant_collection_name} already exists")

        return True
    except Exception as e:
        logger.error(f"Error initializing Qdrant collection: {e}")
        return False

# Initialize the collection when module is loaded
collection_initialized = initialize_qdrant_collection()