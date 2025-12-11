"""Custom exceptions for the application."""
from fastapi import HTTPException, status
from typing import Optional


class AppException(Exception):
    """Base exception for application errors."""
    
    def __init__(self, message: str, status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class NotFoundException(AppException):
    """Resource not found exception."""
    
    def __init__(self, resource: str, identifier: str | int):
        message = f"{resource} with id {identifier} not found"
        super().__init__(message, status_code=status.HTTP_404_NOT_FOUND)
        self.resource = resource
        self.identifier = identifier


class AlreadyExistsException(AppException):
    """Resource already exists exception."""
    
    def __init__(self, resource: str, field: str, value: str):
        message = f"{resource} with {field}='{value}' already exists"
        super().__init__(message, status_code=status.HTTP_400_BAD_REQUEST)
        self.resource = resource
        self.field = field
        self.value = value


class ValidationException(AppException):
    """Validation error exception."""
    
    def __init__(self, message: str, field: Optional[str] = None):
        super().__init__(message, status_code=status.HTTP_400_BAD_REQUEST)
        self.field = field


class AuthenticationException(AppException):
    """Authentication error exception."""
    
    def __init__(self, message: str = "Could not validate credentials"):
        super().__init__(message, status_code=status.HTTP_401_UNAUTHORIZED)


class AuthorizationException(AppException):
    """Authorization error exception."""
    
    def __init__(self, message: str = "Not enough permissions"):
        super().__init__(message, status_code=status.HTTP_403_FORBIDDEN)


class InvalidFileException(ValidationException):
    """Invalid file exception."""
    
    def __init__(self, message: str):
        super().__init__(message, field="file")

