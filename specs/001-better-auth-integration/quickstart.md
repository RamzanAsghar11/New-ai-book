# Quickstart Guide: Better Auth Integration

## Prerequisites
- Node.js 18+ installed
- Python 3.11+ installed
- PostgreSQL database accessible
- Qdrant vector database running
- Existing Docusaurus project set up

## Setup Steps

### 1. Install Dependencies
```bash
# Frontend (Docusaurus)
npm install @better-auth/react @better-auth/client

# Backend (FastAPI)
pip install fastapi uvicorn python-multipart better-auth python-jose[cryptography] passlib[bcrypt] psycopg2-binary
```

### 2. Configure Better Auth
Create the Better Auth configuration in your frontend:

```javascript
// src/auth/better-auth-config.js
import { createAuth } from "@better-auth/client";

export const auth = createAuth({
  baseURL: process.env.BASE_URL || "http://localhost:3000",
  fetch: globalThis.fetch,
});
```

### 3. Set Up Environment Variables
Create a `.env` file with the following variables:

```bash
# Better Auth Configuration
BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-super-secret-key-here

# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/auth_db

# Social Login Providers (optional)
GITHUB_ID=your_github_client_id
GITHUB_SECRET=your_github_client_secret
GOOGLE_ID=your_google_client_id
GOOGLE_SECRET=your_google_client_secret

# Backend Configuration
BACKEND_URL=http://localhost:8000
QDRANT_URL=http://localhost:6333
```

### 4. Initialize Backend Service
Create the FastAPI backend service that validates Better Auth tokens:

```python
# backend/src/services/auth_service.py
import httpx
from typing import Optional
from fastapi import HTTPException, Depends

BETTER_AUTH_BASE_URL = "http://localhost:3000/api/auth"
BETTER_AUTH_SECRET = "your-better-auth-secret"

async def validate_better_auth_token(token: str) -> Optional[dict]:
    """
    Validate a Better Auth token with the Better Auth server
    Returns user info if valid, None if invalid
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{BETTER_AUTH_BASE_URL}/session/verify",
                headers={
                    "Authorization": f"Bearer {BETTER_AUTH_SECRET}",
                    "Content-Type": "application/json"
                },
                json={"session_token": token}
            )
            if response.status_code == 200:
                return response.json()
            return None
        except Exception:
            return None

def require_auth(token: str = Depends(get_token_from_header)):
    """
    Dependency to require authentication for protected endpoints
    """
    user_info = await validate_better_auth_token(token)
    if not user_info:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return user_info
```

### 5. Start Services
```bash
# Start the Docusaurus frontend
cd /path/to/docusaurus
npm start

# Start the FastAPI backend
cd /path/to/backend
uvicorn src.main:app --reload --port 8000
```

## Key Integration Points

### Protecting the Chatbot Widget
The chatbot widget should check authentication status before initialization:

```jsx
// src/components/Chat/ChatWidget.jsx
import { useEffect, useState } from 'react';
import { auth } from '../../auth/better-auth-config';

function ChatWidget() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [checkingAuth, setCheckingAuth] = useState(true);

  useEffect(() => {
    const checkAuth = async () => {
      const session = await auth.getSession();
      setIsAuthenticated(!!session);
      setCheckingAuth(false);
    };
    checkAuth();
  }, []);

  if (checkingAuth) {
    return <div>Loading...</div>;
  }

  if (!isAuthenticated) {
    return (
      <div>
        <p>Please log in to access the chatbot.</p>
        <button onClick={() => auth.signIn()}>Log In</button>
      </div>
    );
  }

  return (
    // Render the actual chatbot widget
    <div className="chatbot-container">...</div>
  );
}
```

### Qdrant User Isolation
When making Qdrant queries, apply user-specific filters:

```python
# backend/src/services/qdrant_service.py
async def search_with_user_filter(user_id: str, query: str):
    """
    Perform Qdrant search with user-specific filtering
    """
    # Public content filter
    public_filter = models.Filter(
        must_not=[
            models.FieldCondition(
                key="user_id",
                match=models.MatchValue(value={"string": user_id})
            )
        ]
    )

    # User-specific content filter
    user_filter = models.Filter(
        must=[
            models.FieldCondition(
                key="user_id",
                match=models.MatchValue(value={"string": user_id})
            )
        ]
    )

    # Combine filters to get both public and user-specific content
    # Implementation depends on Qdrant client specifics
```

## Testing the Integration

### Unit Tests
```bash
# Backend tests
cd backend
python -m pytest tests/unit/

# Frontend tests
cd /path/to/docusaurus
npm test
```

### Integration Tests
1. Verify user can register/login via email or social providers
2. Confirm that protected endpoints require valid authentication
3. Test that Qdrant queries are properly filtered by user_id
4. Validate that chatbot widget is only accessible to authenticated users

## Troubleshooting

### Common Issues
- **Token validation fails**: Ensure Better Auth secret matches between frontend and backend
- **Database connection errors**: Verify PostgreSQL connection string in DATABASE_URL
- **Social login not working**: Check that social provider credentials are correctly configured
- **Qdrant access issues**: Confirm user_id filtering is properly implemented