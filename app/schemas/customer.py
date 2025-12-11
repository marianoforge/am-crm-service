"""Customer schemas for request/response validation."""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CustomerBase(BaseModel):
    """Base customer schema."""

    customer_id: str
    name: str
    surname: str
    photo_url: Optional[str] = None


class CustomerCreate(CustomerBase):
    """Schema for creating a customer."""

    pass


class CustomerUpdate(BaseModel):
    """Schema for updating a customer.
    
    Note: customer_id is immutable and cannot be updated after creation.
    This ensures referential integrity if customer_id is used as an external identifier.
    """

    name: Optional[str] = None
    surname: Optional[str] = None
    photo_url: Optional[str] = None


class CustomerResponse(CustomerBase):
    """Schema for customer response."""

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    created_by_user_id: int
    modified_by_user_id: Optional[int] = None

    class Config:
        from_attributes = True
