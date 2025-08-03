"""
測試所有模組匯入是否正常
用於偵錯匯入問題
"""
import sys
import traceback
from pathlib import Path

def test_import(module_name, description=""):
    """測試單一模組匯入"""
    try:
        __import__(module_name)
        print(f"✅ {module_name} - {description}")
        return True
    except Exception as e:
        print(f"❌ {module_name} - {description}")
        print(f"   錯誤: {e}")
        traceback.print_exc()
        return False

def main():
    """測試所有重要模組"""
    print("🔍 測試模組匯入...")
    print("=" * 50)
    
    # 添加 backend 目錄到 Python 路徑
    backend_path = Path(__file__).parent.parent / "backend"
    if str(backend_path) not in sys.path:
        sys.path.insert(0, str(backend_path))
    
    # 基本依賴
    test_import("fastapi", "FastAPI 框架")
    test_import("uvicorn", "ASGI 伺服器")
    test_import("sqlalchemy", "ORM 框架")
    test_import("asyncpg", "PostgreSQL 非同步驅動")
    test_import("redis", "Redis 客戶端")
    test_import("pydantic", "資料驗證")
    test_import("pydantic_settings", "設定管理")
    
    print("\n🏗️ 測試應用程式模組...")
    print("=" * 50)
    
    # 應用程式模組
    test_import("app.core.config", "應用程式配置")
    test_import("app.core.database", "資料庫配置")
    test_import("app.core.redis", "Redis 配置")
    
    # 資料模型
    test_import("app.models.user", "使用者模型")
    test_import("app.models.issue", "議題模型")
    test_import("app.models.comment", "留言模型")
    test_import("app.models.tag", "標籤模型")
    test_import("app.models.attachment", "附件模型")
    test_import("app.models.history", "歷史模型")
    
    # API 路由
    test_import("app.api.v1.api", "API 路由")
    
    # 主應用程式
    test_import("app.main", "主應用程式")
    
    print("\n🎯 測試應用程式實例化...")
    print("=" * 50)
    
    try:
        from app.main import app
        print("✅ FastAPI 應用程式實例化成功")
        print(f"   應用程式標題: {app.title}")
        print(f"   版本: {app.version}")
    except Exception as e:
        print("❌ FastAPI 應用程式實例化失敗")
        print(f"   錯誤: {e}")
        traceback.print_exc()
    
    print("\n✨ 測試完成!")

if __name__ == "__main__":
    main()