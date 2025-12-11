"""Authentication service."""
from sqlalchemy.orm import Session
from datetime import timedelta
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.core.security import (
    verify_password,
    get_password_hash,
    create_access_token,
)
from app.core.config import settings
from app.core.logging import get_logger
from app.schemas.user import UserCreate
from app.core.exceptions import AlreadyExistsException

logger = get_logger(__name__)


def get_user_by_email(db: Session, email: str) -> User | None:
    """Get user by email."""
    logger.debug("Fetching user by email", extra={"email": email})
    repository = UserRepository(db)
    user = repository.get_by_email(email)
    if user:
        logger.debug(
            "User found", extra={"user_id": user.id, "email": email}
        )
    else:
        logger.debug("User not found", extra={"email": email})
    return user


def create_user(db: Session, user: UserCreate) -> User:
    """Create a new user."""
    logger.info(
        "Creating new user",
        extra={"email": user.email, "full_name": user.full_name}
    )
    repository = UserRepository(db)
    
    # Check if user already exists
    existing = repository.get_by_email(user.email)
    if existing:
        raise AlreadyExistsException("User", "email", user.email)
    
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        hashed_password=hashed_password,
        full_name=user.full_name,
    )
    db_user = repository.create(db_user)
    logger.info(
        "User created successfully",
        extra={"user_id": db_user.id, "email": db_user.email}
    )
    return db_user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Authenticate a user."""
    logger.debug("Attempting user authentication", extra={"email": email})
    user = get_user_by_email(db, email)
    if not user:
        logger.warning("Authentication failed: user not found", extra={"email": email})
        return None
    if not verify_password(password, user.hashed_password):
        logger.warning(
            "Authentication failed: invalid password",
            extra={"email": email, "user_id": user.id}
        )
        return None
    if not user.is_active:
        logger.warning(
            "Authentication failed: user inactive",
            extra={"email": email, "user_id": user.id}
        )
        return None
    logger.info("User authenticated successfully", extra={"user_id": user.id, "email": email})
    return user


def create_user_token(user: User) -> str:
    """Create an access token for a user."""
    logger.debug(
        "Creating access token",
        extra={"user_id": user.id, "expires_minutes": settings.ACCESS_TOKEN_EXPIRE_MINUTES}
    )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id},
        expires_delta=access_token_expires
    )
    logger.debug("Access token created", extra={"user_id": user.id})
    return access_token

