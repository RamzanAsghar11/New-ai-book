import cohere
from typing import List, Dict, Any
import logging
from app.config import settings

logger = logging.getLogger(__name__)

# Initialize Cohere client
cohere_client = cohere.Client(settings.cohere_api_key)

def generate_embeddings(texts: List[str]) -> List[List[float]]:
    """
    Generate embeddings for a list of texts using Cohere API
    """
    if not texts:
        logger.warning("Empty text list provided for embedding")
        return []

    try:
        response = cohere_client.embed(
            texts=texts,
            model="embed-english-v3.0",  # Using a robust English embedding model
            input_type="search_document"  # Optimize for search documents
        )

        if hasattr(response, 'embeddings') and response.embeddings:
            embeddings = [embedding for embedding in response.embeddings]
            logger.info(f"Generated embeddings for {len(texts)} texts")
            return embeddings
        else:
            logger.error("No embeddings returned from Cohere API")
            return []

    except Exception as e:
        logger.error(f"Error generating embeddings: {e}")
        return []

def generate_embedding_for_query(query: str) -> List[float]:
    """
    Generate embedding for a single query using Cohere API
    """
    if not query or not query.strip():
        logger.warning("Empty query provided for embedding")
        return []

    try:
        response = cohere_client.embed(
            texts=[query],
            model="embed-english-v3.0",
            input_type="search_query"  # Optimize for search queries
        )

        if hasattr(response, 'embeddings') and response.embeddings:
            embedding = response.embeddings[0] if len(response.embeddings) > 0 else []
            logger.info(f"Generated embedding for query")
            return embedding
        else:
            logger.error("No embedding returned from Cohere API for query")
            return []

    except Exception as e:
        logger.error(f"Error generating embedding for query: {e}")
        return []

def chunk_document(content: str, chunk_size: int = 1000, overlap: int = 100) -> List[str]:
    """
    Create document chunks for optimal embedding size (task T034)
    """
    if not content or not content.strip():
        return []

    if len(content) <= chunk_size:
        return [content.strip()]

    chunks = []
    start = 0

    while start < len(content):
        end = start + chunk_size

        # If we're at the end, include the remaining content
        if end >= len(content):
            end = len(content)
        else:
            # Try to break at sentence boundary
            original_end = end
            # Look for sentence endings in the last 100 characters before the chunk limit
            search_start = max(start + chunk_size - overlap, start)
            for i in range(min(end, len(content)) - 1, search_start - 1, -1):
                if content[i] in '.!?':
                    end = i + 1  # Include the punctuation
                    break

            # If no sentence boundary found in preferred range, look for paragraph breaks
            if end == original_end:
                for i in range(min(end, len(content)) - 1, search_start - 1, -1):
                    if content[i] == '\n' and i + 1 < len(content) and content[i + 1] == '\n':
                        end = i + 2  # Include both newlines
                        break

        chunk = content[start:end].strip()
        if chunk:
            chunks.append(chunk)

        # Move start position forward
        start = end - overlap if end < len(content) else end

        # Safety check to prevent infinite loops
        if start <= 0 or start >= len(content):
            break
        elif start <= start - chunk_size + overlap:  # No progress made
            # If we're not making progress, advance by chunk_size to avoid infinite loop
            start = min(start + chunk_size, len(content))

    return chunks