#!/bin/bash

echo "🐛 啟動後端偵錯模式..."
echo

cd backend

# 檢查虛擬環境
if [ ! -d "venv" ]; then
    echo "建立虛擬環境..."
    python3 -m venv venv
fi

echo "啟動虛擬環境..."
source venv/bin/activate

echo "安裝依賴..."
pip install -r requirements.txt

echo
echo "🚀 啟動偵錯伺服器..."
python debug_run.py