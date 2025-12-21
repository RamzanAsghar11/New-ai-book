"""
User model for the Better Auth integration.
Represents a registered user with authentication credentials and profile information.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, field_validator


class User(BaseModel):
    """
    User entity representing a registered user with authentication credentials and profile information.

    Fields:
    - id (string): Unique user identifier (UUID)
    - email (string): User's email address (unique, required)
    - name (string): User's display name (optional)
    - email_verified (boolean): Whether email has been verified
    - image (string): Profile image URL (optional)
    - created_at (datetime): Account creation timestamp
    - updated_at (datetime): Last update timestamp
    - provider (string): Authentication provider (email, github, google)
    - password_reset_token (string): Token for password reset (optional)
    - password_reset_expires (datetime): When the password reset token expires (optional)
    """
    id: str
    email: EmailStr
    name: Optional[str] = None
    email_verified: bool = False
    image: Optional[str] = None
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
    provider: str  # email, github, google
    password_reset_token: Optional[str] = None
    password_reset_expires: Optional[datetime] = None

    @field_validator('email')
    def validate_email(cls, v):
        """Validate that email is in correct format."""
        if not v:
            raise ValueError('Email is required')
        return v

    @field_validator('provider')
    def validate_provider(cls, v):
        """Validate that provider is one of the allowed values."""
        if v not in ['email', 'github', 'google']:
            raise ValueError('Provider must be email, github, or google')
        return v