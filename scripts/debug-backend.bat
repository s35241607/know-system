@echo off
echo 🐛 啟動後端偵錯模式...
echo.

cd backend

REM 檢查虛擬環境
if not exist venv (
    echo 建立虛擬環境...
    python -m venv venv
)

echo 啟動虛擬環境...
call venv\Scripts\activate.bat

echo 安裝依賴...
pip install -r requirements.txt

echo.
echo 🚀 啟動偵錯伺服器...
python debug_run.py

pause