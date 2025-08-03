"""
本地偵錯模式啟動腳本（不需要 Docker）
"""
import debugpy
import uvicorn
import os

# 設定偵錯端口
DEBUG_PORT = int(os.getenv("DEBUG_PORT", "5678"))

# 啟動偵錯服務器
debugpy.listen(("localhost", DEBUG_PORT))
print(f"本地偵錯服務器已啟動，監聽端口: {DEBUG_PORT}")
print("可以在 VS Code 中使用 'Python: FastAPI Local Debug' 配置進行偵錯")

if __name__ == "__main__":
    # 設定環境變數（使用預設值，不依賴外部服務）
    os.environ.setdefault("POSTGRES_SERVER", "localhost")
    os.environ.setdefault("REDIS_HOST", "localhost")
    
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="debug",
        access_log=True
    )