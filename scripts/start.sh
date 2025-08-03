#!/bin/bash

echo "🚀 啟動議題追蹤系統..."
echo

# 檢查 Docker 是否運行
if ! docker version >/dev/null 2>&1; then
    echo "❌ Docker 未運行，請先啟動 Docker"
    exit 1
fi

echo "📦 啟動資料庫服務..."
docker-compose -f docker-compose.dev.yml up -d

echo
echo "⏳ 等待資料庫服務啟動..."
sleep 10

echo
echo "🔧 設定後端環境..."
cd backend

# 建立虛擬環境（如果不存在）
if [ ! -d "venv" ]; then
    echo "建立虛擬環境..."
    python3 -m venv venv
fi

echo "啟動虛擬環境..."
source venv/bin/activate

echo "安裝依賴..."
pip install -r requirements.txt

echo
echo "🗄️ 執行資料庫遷移..."
alembic upgrade head

echo
echo "🌐 啟動後端伺服器..."
gnome-terminal --title="Backend Server" -- bash -c "python run.py; exec bash" 2>/dev/null || \
xterm -title "Backend Server" -e "python run.py; bash" 2>/dev/null || \
python run.py &

echo
echo "📱 啟動前端伺服器..."
cd ../frontend
gnome-terminal --title="Frontend Server" -- bash -c "npm run dev; exec bash" 2>/dev/null || \
xterm -title "Frontend Server" -e "npm run dev; bash" 2>/dev/null || \
npm run dev &

echo
echo "✅ 專案啟動完成!"
echo
echo "🔗 訪問連結:"
echo "   前端: http://localhost:5173"
echo "   後端 API: http://localhost:8000"
echo "   API 文件: http://localhost:8000/docs"
echo

read -p "按 Enter 鍵繼續..."