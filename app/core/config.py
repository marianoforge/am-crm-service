"""Application configuration using Pydantic Settings."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database
    DATABASE_URL: str

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Application
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "CRM Service"
    DEBUG: bool = False

    # Uploads
    UPLOAD_DIR: str = "./uploads"
    MAX_UPLOAD_SIZE_MB: int = 5

    # Pagination
    MAX_PAGINATION_LIMIT: int = 1000
    DEFAULT_PAGINATION_LIMIT: int = 100

    # CORS
    ALLOWED_ORIGINS: str = "*"  # Comma-separated list, or "*" for all

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
