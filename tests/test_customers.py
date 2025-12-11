"""Tests for customer endpoints."""

from fastapi import status


def test_create_customer(client, auth_headers):
    """Test creating a customer."""
    response = client.post(
        "/api/v1/customers/",
        json={
            "customer_id": "CUST002",
            "name": "Jane",
            "surname": "Smith",
        },
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["customer_id"] == "CUST002"
    assert data["name"] == "Jane"
    assert data["surname"] == "Smith"
    assert "id" in data
    assert "created_at" in data


def test_create_customer_unauthorized(client):
    """Test creating a customer without authentication."""
    response = client.post(
        "/api/v1/customers/",
        json={
            "customer_id": "CUST002",
            "name": "Jane",
            "surname": "Smith",
        },
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_create_customer_duplicate_id(client, auth_headers, test_customer):
    """Test creating a customer with duplicate customer_id."""
    response = client.post(
        "/api/v1/customers/",
        json={
            "customer_id": "CUST001",
            "name": "Another",
            "surname": "Customer",
        },
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_list_customers(client, auth_headers, test_customer):
    """Test listing customers."""
    response = client.get("/api/v1/customers/", headers=auth_headers)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["customer_id"] == "CUST001"


def test_list_customers_unauthorized(client):
    """Test listing customers without authentication."""
    response = client.get("/api/v1/customers/")
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_get_customer(client, auth_headers, test_customer):
    """Test getting a specific customer."""
    response = client.get(f"/api/v1/customers/{test_customer.id}", headers=auth_headers)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["customer_id"] == "CUST001"
    assert data["name"] == "John"
    assert data["surname"] == "Doe"


def test_get_customer_not_found(client, auth_headers):
    """Test getting a non-existent customer."""
    response = client.get("/api/v1/customers/99999", headers=auth_headers)
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_update_customer(client, auth_headers, test_customer):
    """Test updating a customer."""
    response = client.put(
        f"/api/v1/customers/{test_customer.id}",
        json={
            "name": "Updated",
            "surname": "Name",
        },
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["name"] == "Updated"
    assert data["surname"] == "Name"
    assert "modified_by_user_id" in data


def test_update_customer_not_found(client, auth_headers):
    """Test updating a non-existent customer."""
    response = client.put(
        "/api/v1/customers/99999",
        json={"name": "Updated"},
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_delete_customer(client, auth_headers, test_customer):
    """Test deleting a customer."""
    response = client.delete(
        f"/api/v1/customers/{test_customer.id}",
        headers=auth_headers,
    )
    assert response.status_code == status.HTTP_204_NO_CONTENT

    # Verify customer is deleted
    get_response = client.get(
        f"/api/v1/customers/{test_customer.id}", headers=auth_headers
    )
    assert get_response.status_code == status.HTTP_404_NOT_FOUND


def test_delete_customer_not_found(client, auth_headers):
    """Test deleting a non-existent customer."""
    response = client.delete("/api/v1/customers/99999", headers=auth_headers)
    assert response.status_code == status.HTTP_404_NOT_FOUND
