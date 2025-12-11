"""Customer service."""

from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate
from app.repositories.customer_repository import CustomerRepository
from app.core.logging import get_logger
from app.core.exceptions import AlreadyExistsException

logger = get_logger(__name__)


def get_customers(
    db: Session, skip: int = 0, limit: int = 100
) -> List[Customer]:
    """Get all customers with pagination."""
    logger.debug("Fetching customers", extra={"skip": skip, "limit": limit})
    repository = CustomerRepository(db)
    customers = repository.get_all(skip=skip, limit=limit)
    logger.info(
        "Customers fetched",
        extra={"count": len(customers), "skip": skip, "limit": limit},
    )
    return customers


def get_customer_by_id(db: Session, customer_id: int) -> Optional[Customer]:
    """Get customer by database ID."""
    logger.debug("Fetching customer by ID", extra={"customer_id": customer_id})
    repository = CustomerRepository(db)
    customer = repository.get_by_id(customer_id)
    if customer:
        logger.debug("Customer found", extra={"customer_id": customer_id})
    else:
        logger.debug("Customer not found", extra={"customer_id": customer_id})
    return customer


def get_customer_by_customer_id(
    db: Session, customer_id: str
) -> Optional[Customer]:
    """Get customer by business ID."""
    repository = CustomerRepository(db)
    return repository.get_by_customer_id(customer_id)


def create_customer(
    db: Session, customer: CustomerCreate, user_id: int
) -> Customer:
    """Create a new customer."""
    logger.info(
        "Creating new customer",
        extra={
            "customer_id": customer.customer_id,
            "name": customer.name,
            "surname": customer.surname,
            "created_by_user_id": user_id,
        },
    )
    repository = CustomerRepository(db)

    # Check if customer_id already exists
    existing = repository.get_by_customer_id(customer.customer_id)
    if existing:
        raise AlreadyExistsException(
            "Customer", "customer_id", customer.customer_id
        )

    db_customer = Customer(
        customer_id=customer.customer_id,
        name=customer.name,
        surname=customer.surname,
        photo_url=customer.photo_url,
        created_by_user_id=user_id,
        modified_by_user_id=user_id,
    )
    db_customer = repository.create(db_customer)
    logger.info(
        "Customer created successfully",
        extra={
            "id": db_customer.id,
            "customer_id": db_customer.customer_id,
            "created_by_user_id": user_id,
        },
    )
    return db_customer


def update_customer(
    db: Session,
    customer_id: int,
    customer_update: CustomerUpdate,
    user_id: int,
) -> Optional[Customer]:
    """Update an existing customer."""
    logger.info(
        "Updating customer",
        extra={"customer_id": customer_id, "modified_by_user_id": user_id},
    )
    repository = CustomerRepository(db)
    db_customer = repository.get_by_id(customer_id)
    if not db_customer:
        logger.warning(
            "Customer not found for update", extra={"customer_id": customer_id}
        )
        return None

    # customer_id is immutable and cannot be updated
    # This ensures referential integrity if customer_id is used externally
    
    update_data = customer_update.model_dump(exclude_unset=True)
    logger.debug(
        "Customer update data",
        extra={"customer_id": customer_id, "fields": list(update_data.keys())},
    )
    for field, value in update_data.items():
        setattr(db_customer, field, value)

    db_customer.modified_by_user_id = user_id
    db_customer = repository.update(db_customer)
    logger.info(
        "Customer updated successfully",
        extra={
            "id": db_customer.id,
            "customer_id": customer_id,
            "modified_by_user_id": user_id,
        },
    )
    return db_customer


def delete_customer(db: Session, customer_id: int) -> bool:
    """Delete a customer."""
    logger.info("Deleting customer", extra={"customer_id": customer_id})
    repository = CustomerRepository(db)
    success = repository.delete(customer_id)
    if success:
        logger.info(
            "Customer deleted successfully", extra={"customer_id": customer_id}
        )
    else:
        logger.warning(
            "Customer not found for deletion",
            extra={"customer_id": customer_id},
        )
    return success
