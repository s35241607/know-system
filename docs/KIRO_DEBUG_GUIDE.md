# 🔧 Kiro IDE 偵錯指南

## 🎯 在 Kiro IDE 中偵錯的方法

### 方法一：使用終端偵錯（推薦）

#### Windows:

```bash
# 雙擊執行或在終端執行
scripts\debug-backend.bat
```

#### macOS/Linux:

```bash
./scripts/debug-backend.sh
```

### 方法二：直接運行偵錯腳本

在 Kiro IDE 終端中執行：

```bash
# 啟動虛擬環境
cd backend
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 運行偵錯腳本
python debug_run.py
```

### 方法三：使用根目錄偵錯腳本

```bash
# 在專案根目錄執行
python scripts/debug.py
```

## 🐛 設定中斷點

### 1. 在程式碼中設定中斷點

在你想要偵錯的地方加入：

```python
breakpoint()  # Python 3.7+
# 或
import pdb; pdb.set_trace()  # 舊版本
```

### 2. 使用 debugpy（推薦）

在程式碼開頭加入：

```python
import debugpy
debugpy.listen(5678)
print("等待偵錯器連接...")
debugpy.wait_for_client()
```

然後在 VS Code 或其他支援 debugpy 的編輯器中連接到 localhost:5678

## 🔍 偵錯範例

### 偵錯 FastAPI 路由

1. 在 `backend/app/main.py` 中加入中斷點：

```python
@app.get("/")
async def root():
    breakpoint()  # 在這裡設定中斷點
    return {"message": "議題追蹤系統 API 正在運行"}
```

2. 啟動偵錯伺服器：

```bash
python scripts/debug.py
```

3. 訪問 http://localhost:8000，程式會在中斷點停止

### 偵錯資料模型

1. 在 `backend/app/models/user.py` 中加入中斷點：

```python
class User(Base):
    def __init__(self, **kwargs):
        breakpoint()  # 偵錯使用者建立過程
        super().__init__(**kwargs)
```

## 🛠️ 偵錯工具

### 1. 內建 pdb 偵錯器

```python
import pdb
pdb.set_trace()  # 設定中斷點

# 常用命令：
# n (next) - 下一行
# s (step) - 進入函數
# c (continue) - 繼續執行
# l (list) - 顯示程式碼
# p <variable> - 印出變數值
# q (quit) - 退出偵錯
```

### 2. 使用 debugpy 遠端偵錯

```python
import debugpy

# 啟動偵錯伺服器
debugpy.listen(("localhost", 5678))
print("等待偵錯器連接到 localhost:5678...")
debugpy.wait_for_client()

# 你的程式碼
print("偵錯器已連接！")
```

### 3. 日誌偵錯

```python
import logging

# 設定日誌
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# 在程式碼中使用
logger.debug("偵錯訊息")
logger.info("資訊訊息")
logger.error("錯誤訊息")
```

## 🔧 常見問題解決

### 問題 1: 模組匯入錯誤

```bash
# 確保 PYTHONPATH 設定正確
export PYTHONPATH=/path/to/backend  # Linux/macOS
set PYTHONPATH=C:\path\to\backend   # Windows
```

### 問題 2: 虛擬環境未啟動

```bash
# 確認虛擬環境已啟動
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/macOS
```

### 問題 3: 依賴未安裝

```bash
# 重新安裝依賴
pip install -r backend/requirements.txt
```

## 📊 偵錯最佳實踐

### 1. 使用有意義的中斷點

```python
# 好的做法
if user_id is None:
    breakpoint()  # 檢查為什麼 user_id 是 None

# 避免
breakpoint()  # 沒有明確目的
```

### 2. 使用條件中斷點

```python
# 只在特定條件下中斷
if user.role == "admin":
    breakpoint()
```

### 3. 清理偵錯程式碼

```python
# 使用環境變數控制偵錯
import os
if os.getenv("DEBUG") == "true":
    breakpoint()
```

## 🚀 快速開始偵錯

1. **啟動偵錯環境**

   ```bash
   scripts\debug-backend.bat  # Windows
   ./scripts/debug-backend.sh # Linux/macOS
   ```

2. **在程式碼中設定中斷點**

   ```python
   breakpoint()
   ```

3. **觸發中斷點**

   - 訪問 API 端點
   - 執行特定功能

4. **使用偵錯命令**
   - `n` - 下一行
   - `s` - 進入函數
   - `c` - 繼續執行
   - `p variable_name` - 查看變數

現在你可以在 Kiro IDE 中有效地偵錯你的應用程式了！🎉
