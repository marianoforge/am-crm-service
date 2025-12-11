"""Authentication endpoints."""

from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse, Token
from app.services.auth import (
    create_user,
    authenticate_user,
    create_user_token,
)
from app.core.logging import get_logger
from app.core.exceptions import AuthenticationException
from app.api.dependencies import get_current_user

logger = get_logger(__name__)

router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    logger.info("User registration attempt", extra={"email": user.email})
    # Validation is now done in the service layer
    new_user = create_user(db=db, user=user)
    logger.info(
        "User registered successfully",
        extra={"user_id": new_user.id, "email": new_user.email},
    )
    return new_user


@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """Login and get access token."""
    logger.info("Login attempt", extra={"username": form_data.username})
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        logger.warning(
            "Login failed: invalid credentials",
            extra={"username": form_data.username},
        )
        raise AuthenticationException("Incorrect email or password")
    access_token = create_user_token(user)
    logger.info(
        "Login successful", extra={"user_id": user.id, "email": user.email}
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=UserResponse)
def read_users_me(current_user: User = Depends(get_current_user)):
    """Get current user information."""
    return current_user
