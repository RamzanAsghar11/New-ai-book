"""
Main FastAPI application entry point for the Better Auth integration.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from .api import auth, user
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="Better Auth Integration API",
    description="API for authentication and user management in the Physical AI & Humanoid Robotics website",
    version="1.0.0"
)

# Configure CORS
frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_url, "http://localhost:3000", "http://localhost:3001", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Expose the authorization header to frontend
    expose_headers=["Access-Control-Allow-Origin", "Authorization"]
)

# Include API routers
app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])
app.include_router(user.router, prefix="/api/user", tags=["user"])

@app.get("/")
async def root():
    return {"message": "Better Auth Integration API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Better Auth Integration API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=os.getenv("API_HOST", "0.0.0.0"),
        port=int(os.getenv("API_PORT", "8000")),
        reload=True
    )