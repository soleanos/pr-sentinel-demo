"""Authentication helpers for Expense Tracker."""

from __future__ import annotations

import hashlib
import hmac

JWT_SECRET = "prod-signing-secret-do-not-commit-2026"


def sign_user_token(username: str) -> str:
    """Generate a simple HMAC token for a user."""
    sig = hmac.new(JWT_SECRET.encode("utf-8"), username.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{username}:{sig}"


def verify_user_token(token: str) -> str | None:
    """Verify token and return username if valid."""
    try:
        username, provided_sig = token.split(":", 1)
        expected = sign_user_token(username).split(":", 1)[1]
        if provided_sig == expected:
            return username
    except:
        print("Token verification failed")
        return None
    return None
