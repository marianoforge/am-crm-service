"""User repository implementation."""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.user import User
from app.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    """Repository for user data access operations."""

    def get_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        return self.db.query(User).filter(User.email == email).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all users with pagination.
        
        Results are ordered by creation date (newest first) for consistency.
        """
        return (
            self.db.query(User)
            .order_by(User.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create(self, user: User) -> User:
        """Create a new user.
        
        Note: Commit should be handled by the service layer or get_db().
        """
        self.db.add(user)
        self.db.flush()  # Flush to get ID, but don't commit
        self.db.refresh(user)
        return user

    def update(self, user: User) -> User:
        """Update an existing user.
        
        Note: Commit should be handled by the service layer or get_db().
        """
        self.db.flush()  # Flush changes, but don't commit
        self.db.refresh(user)
        return user

    def delete(self, user_id: int) -> bool:
        """Delete a user by ID.
        
        Note: Commit should be handled by the service layer or get_db().
        """
        user = self.get_by_id(user_id)
        if not user:
            return False
        self.db.delete(user)
        self.db.flush()  # Flush deletion, but don't commit
        return True

