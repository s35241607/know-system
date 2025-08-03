"""
API v1 路由器
"""
from fastapi import APIRouter

# 匯入各個路由模組（將在後續任務中實作）
# from app.api.v1.endpoints import issues, comments, users, auth, attachments

api_router = APIRouter()

# 包含各個端點路由（將在後續任務中實作）
# api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
# api_router.include_router(issues.router, prefix="/issues", tags=["issues"])
# api_router.include_router(comments.router, prefix="/comments", tags=["comments"])
# api_router.include_router(users.router, prefix="/users", tags=["users"])
# api_router.include_router(attachments.router, prefix="/attachments", tags=["attachments"])

@api_router.get("/")
async def api_root():
    """API v1 根端點"""
    breakpoint()  # 設定中斷點
    message = "議題追蹤系統 API v1"
    version = "1.0.0"
    print(f"API v1 根端點被呼叫: {message}")
    return {"message": message, "version": version}