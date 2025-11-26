import reflex as rx
from sqlmodel import SQLModel, Field
from datetime import datetime, timezone


class User(SQLModel, table=True):
    """User model with encrypted sensitive fields."""

    id: int | None = Field(default=None, primary_key=True)
    username: str
    password_hash: str
    email_encrypted: str
    full_name_encrypted: str
    created_at: datetime = datetime.now(timezone.utc)
    is_admin: bool = False


class NewsArticle(SQLModel, table=True):
    """Public news articles."""

    id: int | None = Field(default=None, primary_key=True)
    title: str
    content: str
    summary: str
    category: str
    image_url: str | None = None
    published_at: datetime = datetime.now(timezone.utc)
    author: str


class ContactMessage(SQLModel, table=True):
    """Secure contact messages."""

    id: int | None = Field(default=None, primary_key=True)
    name: str
    email_encrypted: str
    message_encrypted: str
    submitted_at: datetime = datetime.now(timezone.utc)
    is_read: bool = False


class AuditLog(SQLModel, table=True):
    """Audit log for sensitive actions."""

    id: int | None = Field(default=None, primary_key=True)
    username: str
    action: str
    details: str
    timestamp: datetime = datetime.now(timezone.utc)


class UploadedFile(SQLModel, table=True):
    """Track uploaded files metadata."""

    id: int | None = Field(default=None, primary_key=True)
    filename: str
    original_filename: str
    content_type: str
    size: int
    uploaded_at: datetime = datetime.now(timezone.utc)
    uploaded_by: str