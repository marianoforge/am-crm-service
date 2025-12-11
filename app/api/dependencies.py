"""API dependencies for authentication and authorization."""

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.services.auth import get_user_by_email
from app.core.security import decode_access_token
from app.core.logging import get_logger
from app.core.exceptions import AuthenticationException

logger = get_logger(__name__)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> User:
    """Get current authenticated user from JWT token.
    
    This dependency validates the JWT token and returns the authenticated user.
    It can be used in any endpoint that requires authentication.
    
    Args:
        token: JWT token from Authorization header
        db: Database session
        
    Returns:
        Authenticated User instance
        
    Raises:
        AuthenticationException: If token is invalid or user not found
    """
    logger.debug("Validating user token")
    payload = decode_access_token(token)
    if payload is None:
        logger.warning("Invalid token: decode failed")
        raise AuthenticationException("Could not validate credentials")

    email: str = payload.get("sub")
    if email is None:
        logger.warning("Invalid token: missing email in payload")
        raise AuthenticationException("Could not validate credentials")

    user = get_user_by_email(db, email=email)
    if user is None:
        logger.warning("Invalid token: user not found", extra={"email": email})
        raise AuthenticationException("Could not validate credentials")

    logger.debug(
        "User authenticated via token",
        extra={"user_id": user.id, "email": email},
    )
    return user

