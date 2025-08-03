"""
遠端偵錯啟動腳本
"""
import debugpy
import uvicorn
import os

# 啟動 debugpy 伺服器
debugpy.listen(("localhost", 5678))
print("等待偵錯器連接到 localhost:5678...")
print("在 VS Code 中按 F5 並選擇 'Python: Remote Attach' 配置")

if __name__ == "__main__":
    # 設定環境變數
    os.environ["PYTHONPATH"] = os.path.dirname(os.path.abspath(__file__))
    
    # 啟動 uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,  # 遠端偵錯時不要使用 reload
        log_level="debug",
        access_log=True,
        use_colors=True,
    )