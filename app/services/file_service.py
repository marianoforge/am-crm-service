"""File upload and validation service."""
from pathlib import Path
from typing import BinaryIO
from fastapi import UploadFile
from PIL import Image
import io
import uuid
from app.core.config import settings
from app.core.exceptions import InvalidFileException
from app.core.logging import get_logger

logger = get_logger(__name__)


class FileService:
    """Handle file uploads and validation."""

    def __init__(self, upload_dir: str | None = None):
        """Initialize file service.
        
        Args:
            upload_dir: Directory for uploads. Defaults to settings.UPLOAD_DIR
        """
        self.upload_dir = Path(upload_dir or settings.UPLOAD_DIR)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.max_size_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024

    def save_image(self, file: UploadFile) -> str:
        """Save and validate image file.
        
        Args:
            file: Uploaded file from FastAPI
            
        Returns:
            Relative URL path to the saved file
            
        Raises:
            InvalidFileException: If file validation fails
        """
        logger.debug(
            "Processing file upload",
            extra={
                "filename": file.filename,
                "content_type": file.content_type,
                "max_size_mb": settings.MAX_UPLOAD_SIZE_MB,
            },
        )

        # Validate content type
        self._validate_content_type(file)

        # Read file contents
        contents = file.file.read()
        file_size = len(contents)

        # Validate file size
        self._validate_size(contents)

        # Validate image format
        self._validate_image(contents)

        # Save to disk
        return self._save_to_disk(contents, file.filename)

    def _validate_content_type(self, file: UploadFile) -> None:
        """Validate that file is an image.
        
        Args:
            file: Uploaded file
            
        Raises:
            InvalidFileException: If content type is not an image
        """
        if not file.content_type or not file.content_type.startswith("image/"):
            logger.warning(
                "File upload rejected: invalid content type",
                extra={"content_type": file.content_type},
            )
            raise InvalidFileException("File must be an image")

    def _validate_size(self, contents: bytes) -> None:
        """Validate file size.
        
        Args:
            contents: File contents in bytes
            
        Raises:
            InvalidFileException: If file exceeds maximum size
        """
        file_size = len(contents)
        if file_size > self.max_size_bytes:
            logger.warning(
                "File upload rejected: file too large",
                extra={
                    "file_size": file_size,
                    "max_size": self.max_size_bytes,
                },
            )
            raise InvalidFileException(
                f"File size exceeds {settings.MAX_UPLOAD_SIZE_MB}MB"
            )

    def _validate_image(self, contents: bytes) -> None:
        """Validate that contents are a valid image.
        
        Args:
            contents: File contents in bytes
            
        Raises:
            InvalidFileException: If image is invalid
        """
        try:
            image = Image.open(io.BytesIO(contents))
            image.verify()
        except Exception as e:
            logger.warning(
                "File upload rejected: invalid image",
                extra={"error": str(e)},
            )
            raise InvalidFileException("Invalid image file") from e

    def _save_to_disk(
        self, contents: bytes, filename: str | None
    ) -> str:
        """Save image to disk.
        
        Args:
            contents: File contents in bytes
            filename: Original filename (for extension)
            
        Returns:
            Relative URL path to saved file
        """
        # Generate unique filename
        file_extension = Path(filename).suffix if filename else ".jpg"
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = self.upload_dir / unique_filename

        # Save file
        image = Image.open(io.BytesIO(contents))
        image.save(file_path)

        logger.info(
            "File uploaded successfully",
            extra={
                "filename": unique_filename,
                "size": len(contents),
            },
        )

        # Return relative URL
        return f"/uploads/{unique_filename}"


# Singleton instance
file_service = FileService()

