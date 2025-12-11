"""Customer repository implementation."""

from typing import List, Optional
from app.models.customer import Customer
from app.repositories.base import BaseRepository


class CustomerRepository(BaseRepository[Customer]):
    """Repository for customer data access operations."""

    def get_by_id(self, customer_id: int) -> Optional[Customer]:
        """Get customer by database ID."""
        return (
            self.db.query(Customer).filter(Customer.id == customer_id).first()
        )

    def get_by_customer_id(self, customer_id: str) -> Optional[Customer]:
        """Get customer by business ID."""
        return (
            self.db.query(Customer)
            .filter(Customer.customer_id == customer_id)
            .first()
        )

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Customer]:
        """Get all customers with pagination.
        
        Results are ordered by creation date (newest first) for consistency.
        """
        return (
            self.db.query(Customer)
            .order_by(Customer.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create(self, customer: Customer) -> Customer:
        """Create a new customer.
        
        Note: Commit should be handled by the service layer or get_db().
        """
        self.db.add(customer)
        self.db.flush()  # Flush to get ID, but don't commit
        self.db.refresh(customer)
        return customer

    def update(self, customer: Customer) -> Customer:
        """Update an existing customer.
        
        Note: Commit should be handled by the service layer or get_db().
        """
        self.db.flush()  # Flush changes, but don't commit
        self.db.refresh(customer)
        return customer

    def delete(self, customer_id: int) -> bool:
        """Delete a customer by ID.
        
        Note: Commit should be handled by the service layer or get_db().
        """
        customer = self.get_by_id(customer_id)
        if not customer:
            return False
        self.db.delete(customer)
        self.db.flush()  # Flush deletion, but don't commit
        return True
