"""
偵錯模式啟動腳本
支援 VS Code 和其他 IDE 的遠端偵錯
"""
import debugpy
import uvicorn
import os

# 設定偵錯端口
DEBUG_PORT = int(os.getenv("DEBUG_PORT", "5678"))
DEBUG_WAIT = os.getenv("DEBUG_WAIT", "false").lower() == "true"

# 啟動偵錯服務器
debugpy.listen(("0.0.0.0", DEBUG_PORT))
print(f"偵錯服務器已啟動，監聽端口: {DEBUG_PORT}")

if DEBUG_WAIT:
    print("等待偵錯器連接...")
    debugpy.wait_for_client()
    print("偵錯器已連接")

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="debug",
        access_log=True
    )