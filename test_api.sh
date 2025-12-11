#!/bin/bash

# Script para probar la API del CRM Service

BASE_URL="http://localhost:8000"
API_URL="${BASE_URL}/api/v1"

echo "🚀 Testing CRM Service API"
echo "=========================="
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Test 1: Health Check
echo "1️⃣  Testing health check..."
response=$(curl -s -o /dev/null -w "%{http_code}" "${BASE_URL}/health")
if [ "$response" = "200" ]; then
    echo -e "${GREEN}✓${NC} Health check passed"
else
    echo -e "${RED}✗${NC} Health check failed (HTTP $response)"
    exit 1
fi
echo ""

# Test 2: Register User
echo "2️⃣  Registering test user..."
register_response=$(curl -s -X POST "${API_URL}/auth/register" \
    -H "Content-Type: application/json" \
    -d '{
        "email": "test@example.com",
        "password": "testpassword123",
        "full_name": "Test User"
    }')

if echo "$register_response" | grep -q "test@example.com"; then
    echo -e "${GREEN}✓${NC} User registered successfully"
    USER_EMAIL="test@example.com"
else
    if echo "$register_response" | grep -q "already registered"; then
        echo -e "${YELLOW}⚠${NC}  User already exists, continuing..."
        USER_EMAIL="test@example.com"
    else
        echo -e "${RED}✗${NC} Registration failed: $register_response"
        exit 1
    fi
fi
echo ""

# Test 3: Login
echo "3️⃣  Logging in..."
login_response=$(curl -s -X POST "${API_URL}/auth/login" \
    -H "Content-Type: application/x-www-form-urlencoded" \
    -d "username=${USER_EMAIL}&password=testpassword123")

TOKEN=$(echo "$login_response" | grep -o '"access_token":"[^"]*' | cut -d'"' -f4)

if [ -z "$TOKEN" ]; then
    echo -e "${RED}✗${NC} Login failed: $login_response"
    exit 1
else
    echo -e "${GREEN}✓${NC} Login successful"
    echo "   Token: ${TOKEN:0:50}..."
fi
echo ""

# Test 4: Get Current User
echo "4️⃣  Getting current user info..."
me_response=$(curl -s -X GET "${API_URL}/auth/me" \
    -H "Authorization: Bearer ${TOKEN}")

if echo "$me_response" | grep -q "test@example.com"; then
    echo -e "${GREEN}✓${NC} Current user info retrieved"
else
    echo -e "${RED}✗${NC} Failed to get user info: $me_response"
fi
echo ""

# Test 5: Create Customer
echo "5️⃣  Creating customer..."
customer_response=$(curl -s -X POST "${API_URL}/customers/" \
    -H "Authorization: Bearer ${TOKEN}" \
    -H "Content-Type: application/json" \
    -d '{
        "customer_id": "CUST001",
        "name": "John",
        "surname": "Doe"
    }')

CUSTOMER_ID=$(echo "$customer_response" | grep -o '"id":[0-9]*' | head -1 | cut -d':' -f2)

if [ -z "$CUSTOMER_ID" ]; then
    if echo "$customer_response" | grep -q "already exists"; then
        echo -e "${YELLOW}⚠${NC}  Customer ID already exists, fetching existing..."
        # Try to get existing customer
        list_response=$(curl -s -X GET "${API_URL}/customers/" \
            -H "Authorization: Bearer ${TOKEN}")
        CUSTOMER_ID=$(echo "$list_response" | grep -o '"id":[0-9]*' | head -1 | cut -d':' -f2)
        if [ -z "$CUSTOMER_ID" ]; then
            echo -e "${RED}✗${NC} Could not get customer ID"
            exit 1
        fi
    else
        echo -e "${RED}✗${NC} Failed to create customer: $customer_response"
        exit 1
    fi
else
    echo -e "${GREEN}✓${NC} Customer created (ID: $CUSTOMER_ID)"
fi
echo ""

# Test 6: List Customers
echo "6️⃣  Listing customers..."
list_response=$(curl -s -X GET "${API_URL}/customers/" \
    -H "Authorization: Bearer ${TOKEN}")

if echo "$list_response" | grep -q "CUST001"; then
    echo -e "${GREEN}✓${NC} Customers listed successfully"
    COUNT=$(echo "$list_response" | grep -o '"customer_id"' | wc -l | tr -d ' ')
    echo "   Found $COUNT customer(s)"
else
    echo -e "${RED}✗${NC} Failed to list customers"
fi
echo ""

# Test 7: Get Customer by ID
echo "7️⃣  Getting customer by ID..."
get_response=$(curl -s -X GET "${API_URL}/customers/${CUSTOMER_ID}" \
    -H "Authorization: Bearer ${TOKEN}")

if echo "$get_response" | grep -q "John"; then
    echo -e "${GREEN}✓${NC} Customer retrieved successfully"
else
    echo -e "${RED}✗${NC} Failed to get customer: $get_response"
fi
echo ""

# Test 8: Update Customer
echo "8️⃣  Updating customer..."
update_response=$(curl -s -X PUT "${API_URL}/customers/${CUSTOMER_ID}" \
    -H "Authorization: Bearer ${TOKEN}" \
    -H "Content-Type: application/json" \
    -d '{
        "name": "Jane",
        "surname": "Smith"
    }')

if echo "$update_response" | grep -q "Jane"; then
    echo -e "${GREEN}✓${NC} Customer updated successfully"
else
    echo -e "${RED}✗${NC} Failed to update customer: $update_response"
fi
echo ""

# Test 9: Delete Customer (optional - comment out if you want to keep test data)
echo "9️⃣  Deleting customer..."
delete_response=$(curl -s -o /dev/null -w "%{http_code}" -X DELETE "${API_URL}/customers/${CUSTOMER_ID}" \
    -H "Authorization: Bearer ${TOKEN}")

if [ "$delete_response" = "204" ]; then
    echo -e "${GREEN}✓${NC} Customer deleted successfully"
else
    echo -e "${YELLOW}⚠${NC}  Delete returned HTTP $delete_response"
fi
echo ""

echo "=========================="
echo -e "${GREEN}✅ All tests completed!${NC}"
echo ""
echo "📚 API Documentation: ${BASE_URL}/docs"
echo "📖 ReDoc: ${BASE_URL}/redoc"

