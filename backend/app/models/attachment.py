"""
附件資料模型
"""
from sqlalchemy import String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from uuid import uuid4, UUID as PyUUID
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user import User
    from .issue import Issue

from app.core.database import Base


class Attachment(Base):
    """附件模型"""
    __tablename__ = "attachments"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    issue_id: Mapped[PyUUID] = mapped_column(UUID(as_uuid=True), ForeignKey("issues.id"), nullable=False)
    uploaded_by: Mapped[PyUUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    filename: Mapped[str] = mapped_column(String(255), nullable=False)  # 儲存的檔案名稱
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)  # 原始檔案名稱
    mime_type: Mapped[str] = mapped_column(String(100), nullable=False)
    file_size: Mapped[int] = mapped_column(Integer, nullable=False)  # 檔案大小（位元組）
    file_path: Mapped[str] = mapped_column(String(500), nullable=False)  # 檔案儲存路徑
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    # 關聯關係
    issue: Mapped["Issue"] = relationship("Issue", back_populates="attachments")
    uploader: Mapped["User"] = relationship("User", back_populates="uploaded_attachments")

    def __repr__(self) -> str:
        return f"<Attachment(id={self.id}, filename='{self.filename}', size={self.file_size})>"