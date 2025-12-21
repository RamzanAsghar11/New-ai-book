"""
Authentication API endpoints for the Better Auth integration.
"""
from fastapi import APIRouter, Depends, HTTPException, Request
from typing import Dict, Any
from ..services.auth_service import get_current_user, auth_service
from ..services.qdrant_service import qdrant_service
from ..services.user_service import user_service
from pydantic import BaseModel


class TokenVerificationRequest(BaseModel):
    token: str


class QdrantAccessRequest(BaseModel):
    token: str
    query_type: str


class TokenVerificationResponse(BaseModel):
    valid: bool
    user: Dict[str, Any] | None = None


class QdrantAccessResponse(BaseModel):
    allowed: bool
    user_id: str | None = None
    filter: Dict[str, Any] | None = None


class LogoutRequest(BaseModel):
    token: str


class LogoutResponse(BaseModel):
    success: bool


# Create router
router = APIRouter()


@router.post("/verify", response_model=TokenVerificationResponse)
async def verify_token(request: TokenVerificationRequest):
    """
    Verify authentication token.
    Validates a Better Auth token and returns user information if valid.
    """
    result = await auth_service.validate_token(request.token)
    if result.valid and result.user:
        return TokenVerificationResponse(valid=True, user=result.user)
    else:
        return TokenVerificationResponse(valid=False, user=None)


@router.post("/qdrant-access", response_model=QdrantAccessResponse)
async def check_qdrant_access(request: QdrantAccessRequest):
    """
    Check Qdrant access for authenticated user.
    Validates that an authenticated user can access Qdrant with proper user isolation.
    """
    # First verify the token
    token_result = await auth_service.validate_token(request.token)
    if not token_result.valid or not token_result.user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    user_id = token_result.user.get("id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid user in token")

    # Create a filter for Qdrant queries to ensure user isolation
    qdrant_filter = {
        "should": [
            {"key": "user_id", "match": {"value": user_id}},
            {"is_null": {"key": "user_id"}}
        ]
    }

    return QdrantAccessResponse(
        allowed=True,
        user_id=user_id,
        filter=qdrant_filter
    )


@router.post("/logout", response_model=LogoutResponse)
async def logout(request: LogoutRequest, http_request: Request):
    """
    Logout user.
    Invalidates the user's session and performs logout.
    """
    # Get client IP for logging
    client_ip = http_request.client.host if http_request.client else None

    # Terminate the specific session in our tracking
    success = await auth_service.terminate_session(request.token)

    if success:
        # In a real implementation, this would also invalidate the session on the Better Auth side
        # This could be done by calling Better Auth's logout endpoint or invalidating the token
        return LogoutResponse(success=True)
    else:
        # Even if session tracking fails, we still return success to avoid information leakage
        return LogoutResponse(success=True)


@router.post("/logout-all", response_model=LogoutResponse)
async def logout_all(request: Request):
    """
    Logout user from all devices/sessions.
    """
    # Extract token to identify the user
    token = auth_service._extract_token_from_request(request)
    if not token:
        raise HTTPException(status_code=401, detail="Unauthorized: No token provided")

    result = await auth_service.validate_token(token)
    if not result.valid or not result.user:
        raise HTTPException(status_code=401, detail="Unauthorized: Invalid token")

    user_id = result.user.get("id")
    if user_id:
        # Terminate all sessions for this user
        success = await auth_service.terminate_all_user_sessions(user_id)
        if success:
            return LogoutResponse(success=True)

    # Even if session tracking fails, we still return success to avoid information leakage
    return LogoutResponse(success=True)


@router.post("/forgot-password")
async def forgot_password(request: Request):
    """
    Send password reset email.
    This endpoint would generate a reset token and send an email to the user.
    """
    data = await request.json()
    email = data.get("email")

    if not email:
        raise HTTPException(status_code=400, detail="Email is required")

    # Create a password reset token
    reset_token = await user_service.create_password_reset_token(email)

    # Log the password reset request
    auth_logger.log_password_reset_request(email, reset_token is not None)

    if not reset_token:
        # Don't reveal if the email exists or not for security
        return {"success": True, "message": "If an account with this email exists, a password reset link has been sent."}

    # In a real implementation, this would send an email with the reset link
    # For example: send_email(email, f"Reset your password: https://yoursite.com/reset-password?token={reset_token}")

    return {"success": True, "message": "If an account with this email exists, a password reset link has been sent."}


@router.post("/reset-password")
async def reset_password(request: Request):
    """
    Reset user password using a token.
    This endpoint would handle the password reset using a token.
    """
    data = await request.json()
    token = data.get("token")
    new_password = data.get("newPassword")

    if not token or not new_password:
        raise HTTPException(status_code=400, detail="Token and new password are required")

    # Reset the user's password using the token
    success = await user_service.reset_user_password(token, new_password)

    if not success:
        raise HTTPException(status_code=400, detail="Invalid or expired reset token")

    return {"success": True, "message": "Password reset successfully"}


@router.get("/session")
async def get_session(request: Request):
    """
    Get current user session information.
    """
    current_user = await get_current_user(request)
    return {"user": current_user}