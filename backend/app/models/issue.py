"""
議題資料模型
"""
from sqlalchemy import String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from uuid import uuid4, UUID as PyUUID
from enum import Enum as PyEnum
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .user import User
    from .comment import Comment
    from .tag import Tag
    from .attachment import Attachment
    from .history import IssueHistory

from app.core.database import Base


class IssueStatus(PyEnum):
    """議題狀態列舉"""
    OPEN = "open"
    CLOSED = "closed"


class IssuePriority(PyEnum):
    """議題優先權列舉"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Issue(Base):
    """議題模型"""
    __tablename__ = "issues"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[IssueStatus] = mapped_column(Enum(IssueStatus), default=IssueStatus.OPEN, nullable=False)
    priority: Mapped[IssuePriority] = mapped_column(Enum(IssuePriority), default=IssuePriority.MEDIUM, nullable=False)
    author_id: Mapped[PyUUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    assignee_id: Mapped[Optional[PyUUID]] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    closed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    # 關聯關係
    author: Mapped["User"] = relationship("User", foreign_keys=[author_id], back_populates="authored_issues")
    assignee: Mapped[Optional["User"]] = relationship("User", foreign_keys=[assignee_id], back_populates="assigned_issues")
    comments: Mapped[List["Comment"]] = relationship("Comment", back_populates="issue")
    tags: Mapped[List["Tag"]] = relationship("Tag", secondary="issue_tags", back_populates="issues")
    attachments: Mapped[List["Attachment"]] = relationship("Attachment", back_populates="issue")
    history: Mapped[List["IssueHistory"]] = relationship("IssueHistory", back_populates="issue")

    def __repr__(self) -> str:
        return f"<Issue(id={self.id}, title='{self.title}', status='{self.status.value}')>"