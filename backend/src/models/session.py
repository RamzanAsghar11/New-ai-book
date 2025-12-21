"""
Session model for the Better Auth integration.
Represents an active authenticated state for a user.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Session(BaseModel):
    """
    Session entity representing an active authenticated state for a user.

    Fields:
    - id (string): Unique session identifier
    - user_id (string): Reference to the user who owns this session
    - expires_at (datetime): Session expiration timestamp
    - created_at (datetime): Session creation timestamp
    - updated_at (datetime): Last update timestamp
    """
    id: str
    user_id: str
    expires_at: datetime
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    def is_valid(self) -> bool:
        """Check if the session is still valid (not expired)."""
        return datetime.now() < self.expires_at