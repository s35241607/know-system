"""
偵錯模式啟動腳本
包含詳細的日誌和錯誤處理
"""
import uvicorn
import logging
import sys
from pathlib import Path

# 設定日誌
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('debug.log')
    ]
)

logger = logging.getLogger(__name__)

def main():
    """主要啟動函數"""
    try:
        logger.info("開始啟動 FastAPI 偵錯伺服器...")
        
        # 檢查必要檔案
        app_path = Path("app/main.py")
        if not app_path.exists():
            logger.error(f"找不到應用程式檔案: {app_path}")
            sys.exit(1)
        
        logger.info("啟動 uvicorn 伺服器...")
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="debug",
            access_log=True,
            use_colors=True,
            reload_dirs=["app"],
            reload_includes=["*.py"],
        )
        
    except Exception as e:
        logger.error(f"啟動失敗: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()