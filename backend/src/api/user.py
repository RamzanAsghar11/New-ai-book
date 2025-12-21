"""
User API endpoints for the Better Auth integration.
"""
from fastapi import APIRouter, Depends, HTTPException, Request
from typing import Dict, Any
from ..services.auth_service import get_current_user, auth_service
from ..services.user_service import user_service
from pydantic import BaseModel


class UpdateProfileRequest(BaseModel):
    token: str
    name: str | None = None
    bio: str | None = None
    location: str | None = None


class UpdateProfileResponse(BaseModel):
    success: bool


class GetUserProfileResponse(BaseModel):
    id: str
    email: str
    name: str | None
    email_verified: bool
    image: str | None
    created_at: str
    updated_at: str


# Create router
router = APIRouter()


@router.get("/profile", response_model=GetUserProfileResponse)
async def get_user_profile(request: Request):
    """
    Get user profile.
    Retrieves the authenticated user's profile information.
    """
    current_user = await get_current_user(request)
    user_id = current_user.get("id")

    # In a real implementation, we would fetch from database using user_service
    # For now, return the user info from the token
    return GetUserProfileResponse(
        id=current_user.get("id", ""),
        email=current_user.get("email", ""),
        name=current_user.get("name"),
        email_verified=current_user.get("email_verified", False),
        image=current_user.get("image"),
        created_at=current_user.get("created_at", ""),
        updated_at=current_user.get("updated_at", "")
    )


@router.put("/profile", response_model=UpdateProfileResponse)
async def update_user_profile(request: UpdateProfileRequest):
    """
    Update user profile.
    Updates the authenticated user's profile information.
    """
    # Validate token first
    token_result = await auth_service.validate_token(request.token)
    if not token_result.valid or not token_result.user:
        raise HTTPException(status_code=401, detail="Unauthorized")

    user_id = token_result.user.get("id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid user in token")

    # Prepare update data
    update_data = {}
    if request.name is not None:
        update_data["name"] = request.name
    if request.bio is not None:
        update_data["bio"] = request.bio
    if request.location is not None:
        update_data["location"] = request.location

    # Update the user in the database
    updated_user = await user_service.update_user(user_id, update_data)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")

    return UpdateProfileResponse(success=True)