"""
Simple test to verify the basic code structure and imports work
"""
import sys
import os

def test_basic_imports():
    """Test that core modules can be imported without full configuration"""
    print("Testing basic imports...")

    try:
        # Test basic FastAPI import
        from fastapi import FastAPI, APIRouter
        print("✓ FastAPI imports work")
    except ImportError as e:
        print(f"✗ FastAPI import failed: {e}")
        return False

    try:
        # Test other basic imports
        import uvicorn
        from pydantic import BaseModel
        from pydantic_settings import BaseSettings
        print("✓ Basic dependencies work")
    except ImportError as e:
        print(f"✗ Basic dependency import failed: {e}")
        return False

    try:
        # Test our app structure
        from app.main import app
        print("✓ App main module imports successfully")
    except Exception as e:
        print(f"✗ App main module import failed: {e}")
        return False

    try:
        # Test config module (this will use defaults if .env not loaded)
        from app.config import Settings
        print("✓ Config module imports successfully")
    except Exception as e:
        print(f"✗ Config module import failed: {e}")
        return False

    try:
        # Test database module
        from app.database.qdrant_client import qdrant_client
        print("✓ Database module imports successfully")
    except Exception as e:
        print(f"✗ Database module import failed: {e}")
        # This might fail if Qdrant is not running, which is okay for now
        print("  (This might be expected if Qdrant server is not running)")

    try:
        # Test models
        from app.models.content import QueryRequest, QueryResponse
        print("✓ Models import successfully")
    except Exception as e:
        print(f"✗ Models import failed: {e}")
        return False

    try:
        # Test schemas
        from app.schemas.response import APIResponse, ChatResponse
        print("✓ Schemas import successfully")
    except Exception as e:
        print(f"✗ Schemas import failed: {e}")
        return False

    try:
        # Test utilities
        from app.utils.embedding_utils import chunk_document
        print("✓ Utility functions import successfully")
    except Exception as e:
        print(f"✗ Utility functions import failed: {e}")
        return False

    return True

def test_directory_structure():
    """Test that required directories exist"""
    print("\nTesting directory structure...")

    required_dirs = [
        "app",
        "app/api",
        "app/models",
        "app/schemas",
        "app/database",
        "app/utils",
        "app/middleware"
    ]

    all_exist = True
    for directory in required_dirs:
        if os.path.isdir(directory):
            print(f"✓ Directory exists: {directory}")
        else:
            print(f"✗ Directory missing: {directory}")
            all_exist = False

    return all_exist

def test_file_structure():
    """Test that required files exist"""
    print("\nTesting file structure...")

    required_files = [
        "app/__init__.py",
        "app/main.py",
        "app/config.py",
        "app/database/__init__.py",
        "app/database/qdrant_client.py",
        "app/models/__init__.py",
        "app/models/content.py",
        "app/schemas/__init__.py",
        "app/schemas/response.py",
        "app/api/__init__.py",
        "app/api/chat.py",
        "app/api/health.py",
        "app/api/index.py",
        "app/api/status.py",
        "app/utils/__init__.py",
        "app/utils/content_loader.py",
        "app/utils/embedding_utils.py",
        "app/middleware/__init__.py",
        "app/middleware/error_handler.py",
        "requirements.txt",
        ".env.example"
    ]

    all_exist = True
    for file in required_files:
        if os.path.isfile(file):
            print(f"✓ File exists: {file}")
        else:
            print(f"✗ File missing: {file}")
            all_exist = False

    return all_exist

def main():
    print("Running basic verification tests for RAG Chatbot backend...\n")

    test_results = []

    test_results.append(("Basic Imports", test_basic_imports()))
    test_results.append(("Directory Structure", test_directory_structure()))
    test_results.append(("File Structure", test_file_structure()))

    print(f"\nTest Results:")
    passed = 0
    total = len(test_results)

    for test_name, result in test_results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1

    print(f"\nOverall: {passed}/{total} test categories passed")

    if passed == total:
        print("\n🎉 All verification tests passed!")
        print("\nThe backend structure is complete and ready for:")
        print("- Setting up environment variables in .env")
        print("- Running a Qdrant vector database")
        print("- Starting the FastAPI server with: uvicorn app.main:app --reload")
    else:
        print(f"\n⚠ {total - passed} test categories failed")
        print("Check the output above for specific issues.")

    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)