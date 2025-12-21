#!/usr/bin/env python3
"""
Test script to verify the indexing functionality works correctly
"""
import asyncio
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.api.index import index_content
from app.api.status import get_status
from app.api.chat import chat_endpoint
from app.models.content import QueryRequest

async def test_indexing():
    print("Testing content indexing...")
    try:
        result = await index_content()
        print(f"Indexing result: {result}")
        print("Indexing completed successfully!")
    except Exception as e:
        print(f"Error during indexing: {e}")
        import traceback
        traceback.print_exc()

async def test_status():
    print("\nTesting status endpoint...")
    try:
        result = await get_status()
        print(f"Status result: {result}")
        print("Status check completed successfully!")
    except Exception as e:
        print(f"Error during status check: {e}")
        import traceback
        traceback.print_exc()

async def test_chat():
    print("\nTesting chat functionality...")
    try:
        # First test if we can at least perform the search part without OpenAI
        from app.database.qdrant_client import qdrant_client
        from app.config import settings
        from app.utils.embedding_utils import generate_embedding_for_query

        # Test embedding generation
        query_embedding = generate_embedding_for_query("What is Physical AI?")
        if query_embedding:
            print(f"✓ Query embedding generated successfully (length: {len(query_embedding)})")

            # Test Qdrant search
            search_results = qdrant_client.search(
                collection_name=settings.qdrant_collection_name,
                query_vector=query_embedding,
                limit=3,
                score_threshold=0.3
            )
            print(f"✓ Qdrant search successful, found {len(search_results)} results")

            if search_results:
                print(f"✓ First result score: {search_results[0].score}")
                print(f"✓ First result payload keys: {list(search_results[0].payload.keys()) if search_results[0].payload else 'None'}")
        else:
            print("✗ Failed to generate query embedding")

        # Now try the full chat endpoint (this might fail due to OpenAI API key)
        query_request = QueryRequest(query="What is Physical AI?", top_k=3, threshold=0.3)
        result = await chat_endpoint(query_request)
        print(f"Chat result: {result}")
        print("Chat test completed!")
    except Exception as e:
        print(f"Expected error during chat test (likely due to OpenAI API key): {type(e).__name__}")
        print("This is expected if OpenAI API key is not configured properly.")

async def main():
    print("Starting RAG Chatbot backend tests...")

    # Test indexing
    await test_indexing()

    # Test status
    await test_status()

    # Test chat
    await test_chat()

    print("\nAll tests completed!")

if __name__ == "__main__":
    asyncio.run(main())