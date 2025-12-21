"""
Logging utility for authentication events.
"""
import logging
import sys
from datetime import datetime
from typing import Dict, Any, Optional


class AuthLogger:
    """Utility for logging authentication events."""

    def __init__(self):
        self.logger = logging.getLogger("auth_events")
        self.logger.setLevel(logging.INFO)

        # Create console handler with formatting
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)

        # Prevent duplicate handlers
        if not self.logger.handlers:
            self.logger.addHandler(handler)

    def log_login_attempt(self, user_id: Optional[str], email: Optional[str],
                         success: bool, provider: Optional[str] = None,
                         ip_address: Optional[str] = None, user_agent: Optional[str] = None):
        """Log a login attempt."""
        event_data = {
            "event_type": "login_attempt",
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "email": email,
            "success": success,
            "provider": provider,
            "ip_address": ip_address,
            "user_agent": user_agent
        }
        message = f"Login {'successful' if success else 'failed'} for {email or user_id}"
        self.logger.info(message, extra=event_data)

    def log_logout_event(self, user_id: str, token: Optional[str] = None,
                        ip_address: Optional[str] = None):
        """Log a logout event."""
        event_data = {
            "event_type": "logout",
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "token": token,
            "ip_address": ip_address
        }
        message = f"User {user_id} logged out"
        self.logger.info(message, extra=event_data)

    def log_registration_event(self, user_id: str, email: str,
                              provider: str, ip_address: Optional[str] = None):
        """Log a user registration event."""
        event_data = {
            "event_type": "registration",
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "email": email,
            "provider": provider,
            "ip_address": ip_address
        }
        message = f"New user registered: {email}"
        self.logger.info(message, extra=event_data)

    def log_password_reset_request(self, email: str, success: bool,
                                  ip_address: Optional[str] = None):
        """Log a password reset request."""
        event_data = {
            "event_type": "password_reset_request",
            "timestamp": datetime.utcnow().isoformat(),
            "email": email,
            "success": success,
            "ip_address": ip_address
        }
        message = f"Password reset {'requested' if success else 'failed'} for {email}"
        self.logger.info(message, extra=event_data)

    def log_token_validation(self, token_valid: bool, user_id: Optional[str],
                            ip_address: Optional[str] = None,
                            duration_ms: Optional[float] = None):
        """Log a token validation event."""
        event_data = {
            "event_type": "token_validation",
            "timestamp": datetime.utcnow().isoformat(),
            "token_valid": token_valid,
            "user_id": user_id,
            "ip_address": ip_address,
            "duration_ms": duration_ms
        }
        message = f"Token {'valid' if token_valid else 'invalid'} for user {user_id}"
        self.logger.info(message, extra=event_data)

    def log_error(self, error_type: str, error_message: str,
                 user_id: Optional[str] = None,
                 ip_address: Optional[str] = None,
                 details: Optional[Dict[str, Any]] = None):
        """Log an authentication error."""
        event_data = {
            "event_type": "auth_error",
            "timestamp": datetime.utcnow().isoformat(),
            "error_type": error_type,
            "error_message": error_message,
            "user_id": user_id,
            "ip_address": ip_address,
            "details": details
        }
        message = f"Authentication error: {error_type} - {error_message}"
        self.logger.error(message, extra=event_data)


# Global instance
auth_logger = AuthLogger()