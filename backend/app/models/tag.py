"""
標籤資料模型
"""
from sqlalchemy import String, DateTime, Table, Column, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from uuid import uuid4, UUID as PyUUID
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .issue import Issue

from app.core.database import Base


# 議題標籤關聯表
issue_tags = Table(
    "issue_tags",
    Base.metadata,
    Column("issue_id", UUID(as_uuid=True), ForeignKey("issues.id"), primary_key=True),
    Column("tag_id", UUID(as_uuid=True), ForeignKey("tags.id"), primary_key=True),
)


class Tag(Base):
    """標籤模型"""
    __tablename__ = "tags"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    color: Mapped[str] = mapped_column(String(7), nullable=False, default="#007bff")  # 十六進位顏色碼
    description: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    # 關聯關係
    issues: Mapped[List["Issue"]] = relationship("Issue", secondary=issue_tags, back_populates="tags")

    def __repr__(self) -> str:
        return f"<Tag(id={self.id}, name='{self.name}', color='{self.color}')>"