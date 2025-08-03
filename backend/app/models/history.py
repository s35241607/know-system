"""
操作歷史資料模型
"""
from sqlalchemy import DateTime, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID, JSON
from datetime import datetime
from uuid import uuid4, UUID as PyUUID
from enum import Enum as PyEnum
from typing import Dict, Any, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .user import User
    from .issue import Issue

from app.core.database import Base


class ActionType(PyEnum):
    """操作類型列舉"""
    CREATED = "created"
    UPDATED = "updated"
    DELETED = "deleted"
    STATUS_CHANGED = "status_changed"
    ASSIGNED = "assigned"
    UNASSIGNED = "unassigned"
    TAGGED = "tagged"
    UNTAGGED = "untagged"
    COMMENTED = "commented"
    ATTACHMENT_ADDED = "attachment_added"
    ATTACHMENT_REMOVED = "attachment_removed"


class IssueHistory(Base):
    """議題操作歷史模型"""
    __tablename__ = "issue_history"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    issue_id: Mapped[PyUUID] = mapped_column(UUID(as_uuid=True), ForeignKey("issues.id"), nullable=False)
    user_id: Mapped[PyUUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    action_type: Mapped[ActionType] = mapped_column(Enum(ActionType), nullable=False)
    old_values: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    new_values: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    # 關聯關係
    issue: Mapped["Issue"] = relationship("Issue", back_populates="history")
    user: Mapped["User"] = relationship("User", back_populates="actions")

    def __repr__(self) -> str:
        return f"<IssueHistory(id={self.id}, action='{self.action_type.value}', issue_id={self.issue_id})>"