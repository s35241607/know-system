"""
最簡單的 FastAPI 啟動腳本，用於偵錯
"""
from app.main import app
import uvicorn

if __name__ == "__main__":
    print("🚀 啟動 FastAPI 偵錯模式...")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="debug")