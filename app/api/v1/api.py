"""API v1 router."""
from fastapi import APIRouter
from app.api.v1.endpoints import auth, customers

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(customers.router, prefix="/customers", tags=["customers"])

