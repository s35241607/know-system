"""
使用者資料模型
"""
from sqlalchemy import String, Boolean, DateTime, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from uuid import uuid4
from enum import Enum as PyEnum
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .issue import Issue
    from .comment import Comment
    from .attachment import Attachment
    from .history import IssueHistory

from app.core.database import Base


class UserRole(PyEnum):
    """使用者角色列舉"""
    USER = "user"
    ADMIN = "admin"


class User(Base):
    """使用者模型"""
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    avatar_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.USER, nullable=False)
    is_online: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    last_seen: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # 關聯關係
    authored_issues: Mapped[List["Issue"]] = relationship("Issue", foreign_keys="Issue.author_id", back_populates="author")
    assigned_issues: Mapped[List["Issue"]] = relationship("Issue", foreign_keys="Issue.assignee_id", back_populates="assignee")
    comments: Mapped[List["Comment"]] = relationship("Comment", back_populates="author")
    uploaded_attachments: Mapped[List["Attachment"]] = relationship("Attachment", back_populates="uploader")
    actions: Mapped[List["IssueHistory"]] = relationship("IssueHistory", back_populates="user")

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email='{self.email}', name='{self.name}')>"