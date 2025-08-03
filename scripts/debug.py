#!/usr/bin/env python3
"""
Kiro IDE 偵錯啟動腳本
直接在 Kiro IDE 中運行此腳本來啟動偵錯模式
"""
import sys
import os
from pathlib import Path

# 添加 backend 目錄到 Python 路徑
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

# 設定環境變數
os.environ["PYTHONPATH"] = str(backend_path)

def main():
    """主要偵錯啟動函數"""
    print("🚀 啟動 Kiro IDE 偵錯模式...")
    print(f"📁 Backend 路徑: {backend_path}")
    print(f"🐍 Python 路徑: {sys.path[0]}")
    
    try:
        # 測試模組匯入
        print("\n🧪 測試模組匯入...")
        from app.core.config import settings
        print(f"✅ 配置載入成功: {settings.PROJECT_NAME}")
        
        from app.main import app
        print("✅ FastAPI 應用程式載入成功")
        
        # 啟動偵錯伺服器
        print("\n🌐 啟動偵錯伺服器...")
        import uvicorn
        
        # 在偵錯模式下啟動
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="debug",
            access_log=True,
            use_colors=True,
            reload_dirs=[str(backend_path / "app")],
        )
        
    except ImportError as e:
        print(f"❌ 模組匯入失敗: {e}")
        print("\n🔧 請確認:")
        print("1. 虛擬環境已啟動")
        print("2. 依賴已安裝: pip install -r backend/requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 啟動失敗: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()