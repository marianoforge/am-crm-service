"""Customer model."""

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base


class Customer(Base):
    """Customer model."""

    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    photo_url = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Foreign keys
    created_by_user_id = Column(
        Integer, ForeignKey("users.id"), nullable=False
    )
    modified_by_user_id = Column(
        Integer, ForeignKey("users.id"), nullable=True
    )

    # Relationships - only define here to avoid circular import issues
    created_by_user = relationship("User", foreign_keys=[created_by_user_id])
    modified_by_user = relationship("User", foreign_keys=[modified_by_user_id])
