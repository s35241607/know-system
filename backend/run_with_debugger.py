"""
支援 IDE 偵錯的 FastAPI 啟動腳本
"""
import uvicorn
import os

if __name__ == "__main__":
    # 設定環境變數
    os.environ["PYTHONPATH"] = os.path.dirname(os.path.abspath(__file__))
    
    # 啟動 uvicorn，支援 IDE 偵錯
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="debug",
        access_log=True,
        use_colors=True,
        reload_dirs=["app"],
    )