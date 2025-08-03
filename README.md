# 議題追蹤系統

企業級議題追蹤與問題解決系統，採用現代化的前後端分離架構。

## 🚀 快速啟動

### 一鍵啟動

**Windows:**

```bash
scripts\start.bat
```

**macOS/Linux:**

```bash
chmod +x scripts/start.sh
./scripts/start.sh
```

### 偵錯模式

**Windows:**

```bash
scripts\debug-backend.bat
```

**macOS/Linux:**

```bash
./scripts/debug-backend.sh
```

**Kiro IDE:**

```bash
python scripts/debug.py
```

## 🔗 訪問連結

- **前端應用程式**: http://localhost:5173
- **後端 API**: http://localhost:8000
- **API 文件 (Swagger)**: http://localhost:8000/docs
- **API 文件 (ReDoc)**: http://localhost:8000/redoc

## 🛠️ 技術棧

### 後端

- **FastAPI**: 高效能 Python 非同步 Web 框架
- **PostgreSQL**: 企業級關聯式資料庫
- **SQLAlchemy 2.0**: 非同步 Python ORM
- **Redis**: 快取和 WebSocket 訊息廣播
- **Alembic**: 資料庫遷移工具

### 前端

- **Vue 3**: 現代化前端框架（Composition API）
- **Vuetify**: Material Design 元件庫
- **TypeScript**: 類型安全的 JavaScript
- **Vite**: 快速建置工具
- **Pinia**: 狀態管理

## 📁 專案結構

```
├── docs/                   # 📚 專案文件
│   ├── DEBUG_GUIDE.md     # 偵錯指南
│   ├── ARCHITECTURE.md    # 架構說明
│   └── KIRO_DEBUG_GUIDE.md # Kiro IDE 偵錯
├── scripts/               # 🛠️ 啟動腳本
│   ├── start.bat/.sh      # 一鍵啟動
│   ├── debug.py           # 偵錯啟動
│   └── test.py            # 環境測試
├── backend/               # 🐍 後端應用程式
│   ├── app/
│   │   ├── api/          # API 路由
│   │   ├── core/         # 核心配置
│   │   ├── models/       # 資料模型
│   │   ├── services/     # 業務邏輯層
│   │   ├── repositories/ # 資料存取層
│   │   └── schemas/      # Pydantic 驗證模型
│   └── alembic/          # 資料庫遷移
├── frontend/              # 🌐 前端應用程式
│   └── src/
│       ├── components/   # Vue 元件
│       ├── views/        # 頁面元件
│       ├── stores/       # Pinia 狀態管理
│       ├── services/     # API 服務
│       └── types/        # TypeScript 類型
└── docker-compose.dev.yml # 🐳 開發環境容器配置
```

## 🧪 測試與偵錯

### 環境檢查

```bash
python scripts/test.py
```

### 模組匯入測試

```bash
python scripts/test-imports.py
```

### 偵錯技巧

在程式碼中設定中斷點：

```python
breakpoint()  # Python 中斷點
```

## 📚 文件

- [偵錯指南](docs/DEBUG_GUIDE.md) - 完整的偵錯說明
- [架構說明](docs/ARCHITECTURE.md) - 專案架構分析
- [Kiro IDE 偵錯](docs/KIRO_DEBUG_GUIDE.md) - Kiro IDE 專用偵錯指南

## 🎯 功能特色

- ✅ 非同步架構，高效能處理
- ✅ 即時 WebSocket 通訊
- ✅ JWT 認證和 SSO 整合
- ✅ 完整的權限控制系統
- ✅ 檔案上傳和附件管理
- ✅ 操作歷史追蹤
- ✅ 響應式 Material Design UI
- ✅ TypeScript 類型安全

## 🚧 開發狀態

目前已完成：

- [x] 專案結構建立
- [x] 核心基礎設施配置
- [x] 資料模型定義
- [x] 基本前端架構

待實作功能請參考 `.kiro/specs/issue-tracking-system/tasks.md`

## 🤝 開發指南

1. **環境設定**: 執行 `python scripts/test.py` 檢查環境
2. **啟動專案**: 使用 `scripts/start.bat` 或 `scripts/start.sh`
3. **偵錯開發**: 使用 `python scripts/debug.py`
4. **查看文件**: 參考 `docs/` 目錄下的指南

---

**企業級議題追蹤系統** - 讓團隊協作更高效 🚀
