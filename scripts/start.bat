@echo off
echo 🚀 啟動議題追蹤系統...
echo.

REM 檢查 Docker 是否運行
docker version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker 未運行，請先啟動 Docker Desktop
    pause
    exit /b 1
)

echo 📦 啟動資料庫服務...
docker-compose -f docker-compose.dev.yml up -d

echo.
echo ⏳ 等待資料庫服務啟動...
timeout /t 10 /nobreak >nul

echo.
echo 🔧 設定後端環境...
cd backend
if not exist venv (
    echo 建立虛擬環境...
    python -m venv venv
)

echo 啟動虛擬環境...
call venv\Scripts\activate.bat

echo 安裝依賴...
pip install -r requirements.txt

echo.
echo 🗄️ 執行資料庫遷移...
alembic upgrade head

echo.
echo 🌐 啟動後端伺服器...
start "Backend Server" cmd /k "python run.py"

echo.
echo 📱 啟動前端伺服器...
cd ..\frontend
start "Frontend Server" cmd /k "npm run dev"

echo.
echo ✅ 專案啟動完成!
echo.
echo 🔗 訪問連結:
echo    前端: http://localhost:5173
echo    後端 API: http://localhost:8000
echo    API 文件: http://localhost:8000/docs
echo.
pause