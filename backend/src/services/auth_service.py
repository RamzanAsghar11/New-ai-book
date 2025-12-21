"""
Authentication service for validating Better Auth tokens with the backend.
"""
import httpx
import time
from typing import Optional, Dict, Any
from fastapi import HTTPException, Depends, Request
from pydantic import BaseModel
import os
from datetime import datetime
from ..utils.logger import auth_logger


class TokenValidationResult(BaseModel):
    """Result of token validation."""
    valid: bool
    user: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class AuthService:
    """Service for handling authentication token validation."""

    def __init__(self):
        self.better_auth_base_url = os.getenv("BETTER_AUTH_URL", "http://localhost:3000")
        self.better_auth_secret = os.getenv("BETTER_AUTH_SECRET")

        if not self.better_auth_secret:
            raise ValueError("BETTER_AUTH_SECRET environment variable is required")

    async def validate_token(self, token: str) -> TokenValidationResult:
        """
        Validate a Better Auth token with the Better Auth server.
        Returns user info if valid, None if invalid.
        """
        if not token:
            return TokenValidationResult(valid=False, error="No token provided")

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:  # Add timeout for performance
                response = await client.post(
                    f"{self.better_auth_base_url}/api/auth/session/verify",
                    headers={
                        "Authorization": f"Bearer {self.better_auth_secret}",
                        "Content-Type": "application/json"
                    },
                    json={"session_token": token}
                )

                if response.status_code == 200:
                    user_info = response.json()
                    user_data = user_info.get("session", {}).get("user")

                    # Check if token is about to expire or has expired
                    if user_info.get("session", {}).get("expires_at"):
                        import datetime
                        expires_at_str = user_info["session"]["expires_at"]
                        # Parse the expiration time and check if it's expired
                        try:
                            # Assuming the expires_at is in ISO format
                            expires_at = datetime.datetime.fromisoformat(expires_at_str.replace('Z', '+00:00'))
                            now = datetime.datetime.now(datetime.timezone.utc)

                            if now >= expires_at:
                                # Token has expired
                                auth_logger.log_error(
                                    "token_expired",
                                    "Token has expired during validation",
                                    user_id=user_data.get("id") if user_data else None,
                                    details={"expires_at": expires_at_str}
                                )
                                return TokenValidationResult(valid=False, error="Token has expired")
                        except ValueError:
                            # If we can't parse the date, continue with validation
                            pass

                    return TokenValidationResult(valid=True, user=user_data)
                elif response.status_code == 401:
                    # Check if it's a token expiration issue specifically
                    if "expired" in (response.text or "").lower():
                        auth_logger.log_error(
                            "token_expired",
                            "Token validation failed due to expiration",
                            details={"response_status": response.status_code}
                        )
                    return TokenValidationResult(valid=False, error="Unauthorized: Invalid token")
                elif response.status_code == 400:
                    return TokenValidationResult(valid=False, error="Bad Request: Invalid token format")
                else:
                    return TokenValidationResult(valid=False, error=f"Token validation failed: {response.status_code}")
        except httpx.TimeoutException:
            return TokenValidationResult(valid=False, error="Token validation timeout")
        except httpx.RequestError as e:
            return TokenValidationResult(valid=False, error=f"Network error during token validation: {str(e)}")
        except Exception as e:
            return TokenValidationResult(valid=False, error=f"Token validation error: {str(e)}")

    # In-memory storage for active sessions (in production, use Redis or database)
    active_sessions = {}

    async def require_auth(self, request: Request) -> Dict[str, Any]:
        """
        Dependency to require authentication for protected endpoints.
        """
        token = self._extract_token_from_request(request)
        if not token:
            raise HTTPException(status_code=401, detail="Unauthorized: No token provided")

        result = await self.validate_token(token)
        if not result.valid or not result.user:
            raise HTTPException(status_code=401, detail="Unauthorized: Invalid token")

        user_id = result.user.get("id")
        if user_id:
            # Handle concurrent session policies
            await self._manage_user_sessions(user_id, token)

        return result.user

    async def _manage_user_sessions(self, user_id: str, token: str):
        """
        Manage user sessions according to security policies.
        This is a simplified implementation - in production, use Redis or database.
        """
        import time
        current_time = time.time()

        # Check if user already has active sessions
        if user_id in self.active_sessions:
            user_sessions = self.active_sessions[user_id]
            # Clean up expired sessions
            active_user_sessions = {
                tok: timestamp for tok, timestamp in user_sessions.items()
                if current_time - timestamp < 3600 * 24 * 7  # 1 week session timeout
            }
            self.active_sessions[user_id] = active_user_sessions

            # Check concurrent session limit (configurable)
            max_sessions = int(os.getenv("MAX_CONCURRENT_SESSIONS", "5"))
            if len(active_user_sessions) >= max_sessions:
                # Remove oldest session if limit reached
                oldest_token = min(active_user_sessions.keys(), key=lambda k: active_user_sessions[k])
                del self.active_sessions[user_id][oldest_token]

        # Add current session
        if user_id not in self.active_sessions:
            self.active_sessions[user_id] = {}
        self.active_sessions[user_id][token] = current_time

    async def terminate_session(self, token: str) -> bool:
        """
        Terminate a specific session.
        """
        # Remove from active sessions tracking
        for user_id, sessions in self.active_sessions.items():
            if token in sessions:
                del sessions[token]
                if not sessions:  # Remove user if no more sessions
                    del self.active_sessions[user_id]
                auth_logger.log_logout_event(user_id, token)
                return True
        return False

    async def terminate_all_user_sessions(self, user_id: str) -> bool:
        """
        Terminate all sessions for a specific user (logout everywhere).
        """
        if user_id in self.active_sessions:
            del self.active_sessions[user_id]
            auth_logger.log_logout_event(user_id, "all_sessions")
            return True
        return False

    def _extract_token_from_request(self, request: Request) -> Optional[str]:
        """Extract token from request headers or cookies."""
        # Try to get token from Authorization header
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            return auth_header[7:]  # Remove "Bearer " prefix

        # Try to get token from cookies
        token = request.cookies.get("better-auth.session_token")
        if token:
            return token

        return None

    async def handle_token_expiration(self, token: str) -> bool:
        """
        Handle token expiration edge case.
        This method would be called when we detect a token has expired.
        In a real implementation, this might refresh the token or notify the user.
        """
        # Log the token expiration event
        auth_logger.log_error(
            "token_expired",
            "Token has expired and needs to be refreshed",
            details={"token": token[:10] + "..." if token else "None"}
        )

        # In a real implementation, you might try to refresh the token here
        # For now, just return False to indicate the token needs to be refreshed
        return False


# Global instance
auth_service = AuthService()


async def get_current_user(request: Request = None) -> Dict[str, Any]:
    """Dependency to get current authenticated user."""
    if request is None:
        raise HTTPException(status_code=400, detail="Request object required")

    return await auth_service.require_auth(request)