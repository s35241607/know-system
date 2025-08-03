# 議題追蹤系統 - 啟動與偵錯指南

## 🚀 專案啟動步驟

### 1. 環境準備

#### 安裝必要工具

- Python 3.11+
- Node.js 18+
- Docker Desktop (用於資料庫)

#### 檢查工具版本

```bash
python --version
node --version
docker --version
```

### 2. 啟動資料庫服務

#### 方法一：使用 Docker (推薦)

```bash
# 啟動 PostgreSQL 和 Redis
docker-compose -f docker-compose.dev.yml up -d

# 檢查服務狀態
docker-compose -f docker-compose.dev.yml ps

# 查看日誌
docker-compose -f docker-compose.dev.yml logs
```

#### 方法二：本地安裝

如果不使用 Docker，需要本地安裝：

- PostgreSQL 15+
- Redis 7+

### 3. 後端啟動

```bash
# 進入後端目錄
cd backend

# 建立虛擬環境 (推薦)
python -m venv venv

# 啟動虛擬環境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安裝依賴
pip install -r requirements.txt

# 複製環境變數檔案
copy .env.example .env  # Windows
cp .env.example .env    # macOS/Linux

# 執行資料庫遷移 (資料庫服務啟動後)
alembic upgrade head

# 啟動開發伺服器
python run.py
```

後端將在 http://localhost:8000 啟動

### 4. 前端啟動

```bash
# 開新終端，進入前端目錄
cd frontend

# 安裝依賴
npm install

# 啟動開發伺服器
npm run dev
```

前端將在 http://localhost:5173 啟動

## 🐛 偵錯配置

### VS Code 偵錯配置

創建 `.vscode/launch.json`：

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: FastAPI",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/backend/run.py",
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}/backend",
      "env": {
        "PYTHONPATH": "${workspaceFolder}/backend"
      },
      "justMyCode": false
    },
    {
      "name": "Python: Alembic Migration",
      "type": "python",
      "request": "launch",
      "module": "alembic",
      "args": ["upgrade", "head"],
      "console": "integratedTerminal",
      "cwd": "${workspaceFolder}/backend"
    }
  ]
}
```

### PyCharm 偵錯配置

1. 開啟 PyCharm
2. 設定 Python 解釋器為虛擬環境
3. 建立新的 Run Configuration：
   - Script path: `backend/run.py`
   - Working directory: `backend/`
   - Environment variables: 設定 `PYTHONPATH=backend/`

### 前端偵錯

#### Chrome DevTools

1. 開啟 http://localhost:5173
2. 按 F12 開啟開發者工具
3. 在 Sources 標籤中設定中斷點

#### VS Code 前端偵錯

安裝 "Debugger for Chrome" 擴充套件，然後在 `.vscode/launch.json` 添加：

```json
{
  "name": "Launch Chrome",
  "type": "chrome",
  "request": "launch",
  "url": "http://localhost:5173",
  "webRoot": "${workspaceFolder}/frontend/src"
}
```

## 🔧 常見問題排除

### 後端問題

#### 1. 模組匯入錯誤

```bash
# 確保 PYTHONPATH 設定正確
export PYTHONPATH="${PWD}/backend:$PYTHONPATH"  # macOS/Linux
set PYTHONPATH=%CD%\backend;%PYTHONPATH%       # Windows
```

#### 2. 資料庫連線失敗

```bash
# 檢查資料庫服務
docker-compose -f docker-compose.dev.yml ps

# 重啟資料庫服務
docker-compose -f docker-compose.dev.yml restart postgres

# 檢查連線
python -c "import asyncpg; print('asyncpg installed')"
```

#### 3. Redis 連線失敗

```bash
# 檢查 Redis 服務
docker-compose -f docker-compose.dev.yml logs redis

# 測試 Redis 連線
docker exec -it know-system-redis-1 redis-cli ping
```

### 前端問題

#### 1. 依賴安裝失敗

```bash
# 清除快取
npm cache clean --force

# 刪除 node_modules 重新安裝
rm -rf node_modules package-lock.json  # macOS/Linux
rmdir /s node_modules & del package-lock.json  # Windows
npm install
```

#### 2. API 連線失敗

檢查 `frontend/vite.config.ts` 中的 proxy 設定是否正確

## 📊 監控與日誌

### 後端日誌

```bash
# 查看應用程式日誌
tail -f backend/logs/app.log

# 查看 uvicorn 日誌
python run.py --log-level debug
```

### 資料庫日誌

```bash
# 查看 PostgreSQL 日誌
docker-compose -f docker-compose.dev.yml logs postgres

# 查看 Redis 日誌
docker-compose -f docker-compose.dev.yml logs redis
```

### API 測試

```bash
# 健康檢查
curl http://localhost:8000/health

# API 文件
# 瀏覽器開啟: http://localhost:8000/docs
```

## 🎯 偵錯技巧

### 1. 設定中斷點

- Python: 使用 `breakpoint()` 或 IDE 中斷點
- JavaScript: 使用 `debugger;` 或瀏覽器中斷點

### 2. 日誌偵錯

```python
# Python 日誌
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logger.debug("偵錯訊息")
```

```javascript
// JavaScript 日誌
console.log("偵錯訊息");
console.error("錯誤訊息");
console.table(data); // 表格形式顯示資料
```

### 3. 資料庫偵錯

```python
# 啟用 SQLAlchemy 查詢日誌
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,  # 顯示所有 SQL 查詢
)
```

### 4. 網路請求偵錯

```javascript
// Axios 請求攔截器
api.interceptors.request.use((request) => {
  console.log("發送請求:", request);
  return request;
});

api.interceptors.response.use(
  (response) => {
    console.log("收到回應:", response);
    return response;
  },
  (error) => {
    console.error("請求錯誤:", error);
    return Promise.reject(error);
  },
);
```

## 🚨 緊急重啟

如果遇到嚴重問題，可以完全重啟環境：

```bash
# 停止所有服務
docker-compose -f docker-compose.dev.yml down

# 清除所有容器和資料
docker-compose -f docker-compose.dev.yml down -v

# 重新啟動
docker-compose -f docker-compose.dev.yml up -d

# 重新執行遷移
cd backend
alembic upgrade head

# 重啟應用程式
python run.py
```
