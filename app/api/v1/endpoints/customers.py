"""Customer endpoints."""

from fastapi import APIRouter, Depends, UploadFile, File, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.config import settings
from app.db.session import get_db
from app.models.user import User
from app.api.dependencies import get_current_user
from app.schemas.customer import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)
from app.services.customer import (
    get_customers,
    get_customer_by_id,
    create_customer,
    update_customer,
    delete_customer,
)
from app.services.file_service import file_service
from app.core.logging import get_logger
from app.core.exceptions import NotFoundException

logger = get_logger(__name__)

router = APIRouter()


@router.get("/", response_model=List[CustomerResponse])
def list_customers(
    skip: int = Query(default=0, ge=0, description="Number of records to skip"),
    limit: int = Query(
        default=settings.DEFAULT_PAGINATION_LIMIT,
        ge=1,
        le=settings.MAX_PAGINATION_LIMIT,
        description="Maximum number of records to return",
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all customers."""
    customers = get_customers(db, skip=skip, limit=limit)
    return customers


@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get customer by ID."""
    customer = get_customer_by_id(db, customer_id=customer_id)
    if customer is None:
        raise NotFoundException("Customer", customer_id)
    return customer


@router.post(
    "/",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_new_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new customer."""
    # Validation is now done in the service layer
    return create_customer(db=db, customer=customer, user_id=current_user.id)


@router.post("/{customer_id}/photo", response_model=CustomerResponse)
def upload_customer_photo(
    customer_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Upload a photo for a customer."""
    customer = get_customer_by_id(db, customer_id=customer_id)
    if customer is None:
        raise NotFoundException("Customer", customer_id)

    # Save uploaded file
    photo_url = file_service.save_image(file)

    # Update customer
    customer.photo_url = photo_url
    customer.modified_by_user_id = current_user.id
    # Commit is handled automatically by get_db() dependency
    db.refresh(customer)

    return customer


@router.put("/{customer_id}", response_model=CustomerResponse)
def update_existing_customer(
    customer_id: int,
    customer_update: CustomerUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update an existing customer."""
    # Validation is now done in the service layer
    customer = update_customer(
        db, customer_id, customer_update, current_user.id
    )
    if customer is None:
        raise NotFoundException("Customer", customer_id)
    return customer


@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete an existing customer."""
    success = delete_customer(db, customer_id=customer_id)
    if not success:
        raise NotFoundException("Customer", customer_id)
    return None
