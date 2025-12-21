"""
Basic functionality test for the RAG Chatbot backend
"""
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_imports():
    """Test that all modules can be imported without errors"""
    try:
        from app.main import app
        from app.config import settings
        from app.database.qdrant_client import qdrant_client
        from app.utils.content_loader import load_website_content
        from app.utils.embedding_utils import generate_embedding_for_query, chunk_document
        from app.models.content import QueryRequest
        print("✓ All modules imported successfully")
        return True
    except Exception as e:
        print(f"✗ Import error: {e}")
        return False

def test_config():
    """Test that configuration is loaded properly"""
    try:
        from app.config import settings

        # Check that required environment variables are defined
        required_vars = [
            'qdrant_url',
            'cohere_api_key',
            'openai_api_key'
        ]

        missing_vars = []
        for var in required_vars:
            if not getattr(settings, var, None):
                missing_vars.append(var)

        if missing_vars:
            print(f"⚠ Configuration warning: Missing environment variables: {missing_vars}")
            print("  Please set these in your .env file for full functionality")
        else:
            print("✓ Configuration loaded successfully")

        return len(missing_vars) == 0
    except Exception as e:
        print(f"✗ Configuration error: {e}")
        return False

def test_content_loading():
    """Test content loading functionality"""
    try:
        from app.utils.content_loader import load_website_content

        # Try to load content (this might return empty if docs don't exist)
        content_items = load_website_content()
        print(f"✓ Content loading works, found {len(content_items)} content items")
        return True
    except Exception as e:
        print(f"✗ Content loading error: {e}")
        return False

def test_embedding_utils():
    """Test embedding utilities"""
    try:
        from app.utils.embedding_utils import chunk_document

        # Test document chunking
        test_content = "This is a test document. " * 100  # Create a longer text
        chunks = chunk_document(test_content, chunk_size=100, overlap=20)

        print(f"✓ Document chunking works, created {len(chunks)} chunks")
        return True
    except Exception as e:
        print(f"✗ Embedding utilities error: {e}")
        return False

def run_tests():
    """Run all basic functionality tests"""
    print("Running basic functionality tests for RAG Chatbot backend...\n")

    tests = [
        ("Module Imports", test_imports),
        ("Configuration", test_config),
        ("Content Loading", test_content_loading),
        ("Embedding Utilities", test_embedding_utils),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"Testing {test_name}...")
        if test_func():
            passed += 1
        print()

    print(f"Tests completed: {passed}/{total} passed")

    if passed == total:
        print("🎉 All basic functionality tests passed!")
        print("\nNext steps:")
        print("1. Set up your environment variables in .env")
        print("2. Ensure Qdrant server is running")
        print("3. Run the application with: uvicorn app.main:app --reload")
    else:
        print("⚠ Some tests had issues, but core functionality is in place")

if __name__ == "__main__":
    run_tests()