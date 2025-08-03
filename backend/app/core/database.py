"""
SQLAlchemy 2.0 非同步資料庫配置
"""
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from typing import AsyncGenerator

from app.core.config import settings


# 建立非同步引擎
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,  # 開發時顯示 SQL 查詢
    future=True,
    pool_pre_ping=True,  # 連線池健康檢查
    pool_recycle=300,    # 連線回收時間（秒）
)

# 建立非同步會話工廠
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """SQLAlchemy 基礎模型類別"""
    pass


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """
    非同步資料庫會話依賴注入
    用於 FastAPI 依賴注入系統
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def init_db() -> None:
    """
    初始化資料庫
    建立所有表格
    """
    # 匯入所有模型以確保它們被註冊
    from app.models import user, issue, comment, tag, attachment, history  # noqa
    
    async with engine.begin() as conn:
        # 在開發環境中，可以選擇重新建立所有表格
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)