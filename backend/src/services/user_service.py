"""
User service for managing user-related operations.
"""
import uuid
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
from passlib.context import CryptContext
from ..models.user import User


class UserService:
    """Service for handling user-related operations."""

    def __init__(self):
        # In a real implementation, this would connect to a database
        # For now, we'll use an in-memory store for demonstration
        self.users_db = {}  # This would be replaced with actual database calls
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a plain password against a hashed password."""
        return self.pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """Hash a password."""
        return self.pwd_context.hash(password)

    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        """Get a user by their ID."""
        # In a real implementation, this would query the database
        user_data = self.users_db.get(user_id)
        if user_data:
            return User(**user_data)
        return None

    async def get_user_by_email(self, email: str) -> Optional[User]:
        """Get a user by their email."""
        # In a real implementation, this would query the database
        for user_data in self.users_db.values():
            if user_data.get('email') == email:
                return User(**user_data)
        return None

    async def create_user(self, user_data: Dict[str, Any]) -> User:
        """Create a new user."""
        # In a real implementation, this would insert into the database
        user = User(**user_data)
        self.users_db[user.id] = user.model_dump()
        return user

    async def update_user(self, user_id: str, update_data: Dict[str, Any]) -> Optional[User]:
        """Update an existing user."""
        # In a real implementation, this would update the database
        if user_id in self.users_db:
            user_dict = self.users_db[user_id].copy()
            for key, value in update_data.items():
                if hasattr(User, key):
                    user_dict[key] = value
            user_dict['updated_at'] = datetime.now()
            updated_user = User(**user_dict)
            self.users_db[user_id] = updated_user.model_dump()
            return updated_user
        return None

    async def delete_user(self, user_id: str) -> bool:
        """Delete a user."""
        # In a real implementation, this would delete from the database
        if user_id in self.users_db:
            del self.users_db[user_id]
            return True
        return False

    async def create_password_reset_token(self, email: str) -> Optional[str]:
        """Create a password reset token for a user."""
        user = await self.get_user_by_email(email)
        if not user:
            return None

        # Generate a reset token
        reset_token = str(uuid.uuid4())

        # Set expiration time (1 hour from now)
        expires = datetime.now() + timedelta(hours=1)

        # Update user with reset token and expiration
        update_data = {
            'password_reset_token': reset_token,
            'password_reset_expires': expires
        }

        updated_user = await self.update_user(user.id, update_data)
        return reset_token if updated_user else None

    async def reset_user_password(self, token: str, new_password: str) -> bool:
        """Reset a user's password using a reset token."""
        # Find user with the matching reset token that hasn't expired
        user = None
        user_id = None

        for id, user_data in self.users_db.items():
            if (user_data.get('password_reset_token') == token and
                user_data.get('password_reset_expires') and
                user_data['password_reset_expires'] > datetime.now()):
                user_id = id
                user = User(**user_data)
                break

        if not user or not user_id:
            return False

        # Hash the new password
        hashed_password = self.get_password_hash(new_password)

        # Update user with new password and clear reset token
        update_data = {
            'password_reset_token': None,
            'password_reset_expires': None,
            # In a real implementation, you'd also update a password field
        }

        updated_user = await self.update_user(user_id, update_data)
        return updated_user is not None


# Global instance
user_service = UserService()