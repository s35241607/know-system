"""
FastAPI 非同步應用程式主要入口點
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import init_db
from app.api.v1.api import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """應用程式生命週期管理"""
    # 啟動時初始化資料庫（暫時註解掉，等資料庫服務啟動後再開啟）
    # await init_db()
    print("應用程式啟動完成")
    yield
    # 關閉時清理資源
    print("應用程式關閉")


def create_application() -> FastAPI:
    """建立 FastAPI 應用程式實例"""
    app = FastAPI(
        title=settings.PROJECT_NAME,
        description="議題追蹤與問題解決系統",
        version="1.0.0",
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        lifespan=lifespan
    )

    # 設定 CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.BACKEND_CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # 包含 API 路由
    app.include_router(api_router, prefix=settings.API_V1_STR)

    return app


app = create_application()


@app.get("/")
async def root():
    """根路徑健康檢查"""
    message = "議題追蹤系統 API 正在運行"
    print(f"處理根路徑請求: {message}")
    return {"message": message}


@app.get("/health")
async def health_check():
    """健康檢查端點"""
    status = "healthy"
    service = "issue-tracking-api"
    print(f"健康檢查: {status}")
    return {"status": status, "service": service}