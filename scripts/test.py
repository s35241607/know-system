#!/usr/bin/env python3
"""
快速測試腳本 - 驗證專案環境是否正確設定
"""
import sys
import subprocess
import requests
import time
from pathlib import Path

def run_command(cmd, description):
    """執行命令並返回結果"""
    print(f"🔍 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print(f"✅ {description} - 成功")
            return True
        else:
            print(f"❌ {description} - 失敗")
            print(f"   錯誤: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print(f"⏰ {description} - 超時")
        return False
    except Exception as e:
        print(f"❌ {description} - 異常: {e}")
        return False

def check_url(url, description, timeout=5):
    """檢查 URL 是否可訪問"""
    print(f"🌐 檢查 {description}...")
    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code == 200:
            print(f"✅ {description} - 可訪問 (狀態碼: {response.status_code})")
            return True
        else:
            print(f"⚠️ {description} - 狀態碼: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ {description} - 無法訪問: {e}")
        return False

def main():
    """主測試函數"""
    print("🚀 議題追蹤系統 - 環境檢查")
    print("=" * 50)
    
    # 檢查基本工具
    print("\n📋 檢查基本工具...")
    tools_ok = True
    tools_ok &= run_command("python --version", "Python 版本")
    tools_ok &= run_command("node --version", "Node.js 版本")
    tools_ok &= run_command("docker --version", "Docker 版本")
    
    if not tools_ok:
        print("\n❌ 基本工具檢查失敗，請先安裝必要工具")
        return False
    
    # 檢查專案結構
    print("\n📁 檢查專案結構...")
    required_files = [
        "backend/app/main.py",
        "backend/requirements.txt",
        "frontend/package.json",
        "docker-compose.dev.yml"
    ]
    
    structure_ok = True
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✅ {file_path} - 存在")
        else:
            print(f"❌ {file_path} - 不存在")
            structure_ok = False
    
    if not structure_ok:
        print("\n❌ 專案結構不完整")
        return False
    
    # 檢查 Docker 服務
    print("\n🐳 檢查 Docker 服務...")
    docker_ok = run_command("docker-compose -f docker-compose.dev.yml ps", "Docker Compose 狀態")
    
    # 檢查服務連線（如果服務正在運行）
    print("\n🔗 檢查服務連線...")
    services = [
        ("http://localhost:8000/health", "後端 API 健康檢查"),
        ("http://localhost:8000/docs", "API 文件"),
        ("http://localhost:5173", "前端應用程式"),
    ]
    
    for url, description in services:
        check_url(url, description)
    
    # 檢查資料庫連線（如果 Docker 服務運行）
    if docker_ok:
        print("\n🗄️ 檢查資料庫連線...")
        run_command("docker exec know-system-postgres-1 pg_isready -U postgres", "PostgreSQL 連線")
        run_command("docker exec know-system-redis-1 redis-cli ping", "Redis 連線")
    
    print("\n✨ 環境檢查完成!")
    print("\n📖 如需詳細啟動說明，請參考:")
    print("   - docs/DEBUG_GUIDE.md")
    print("   - docs/ARCHITECTURE.md")
    print("\n🚀 快速啟動:")
    print("   Windows: scripts\\start.bat")
    print("   macOS/Linux: ./scripts/start.sh")

if __name__ == "__main__":
    main()