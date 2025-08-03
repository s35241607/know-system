# 設計文件

## 概述

議題追蹤與問題解決系統是一個基於現代 Web 技術棧的企業級應用程式，採用前後端分離的非同步架構。系統整合公司現有的 SSO 認證機制，透過 Kong API Gateway 提供安全可靠的 API 服務，並使用 WebSocket 提供即時協作功能，支援議題管理、即時討論、進度追蹤和知識累積等核心功能。

## 架構

### 整體架構圖

```mermaid
graph TB
    subgraph "前端層"
        A[Vue 3 + Vuetify UI]
        B[Axios HTTP Client]
        C[WebSocket Client]
        D[Vite 開發伺服器]
    end

    subgraph "API Gateway 層"
        E[Kong API Gateway]
        F[JWT 驗證插件]
        G[速率限制插件]
        H[WebSocket 代理]
    end

    subgraph "後端服務層"
        I[FastAPI 非同步應用程式]
        J[WebSocket 管理器]
        K[認證中介軟體]
        L[業務邏輯層]
    end

    subgraph "資料層"
        M[PostgreSQL 資料庫]
        N[SQLAlchemy 非同步 ORM]
        O[Redis 快取/訊息佇列]
        P[檔案儲存系統]
    end

    subgraph "外部服務"
        Q[公司 SSO 系統]
        R[SMTP 郵件服務]
    end

    A --> B
    A --> C
    B --> E
    C --> H
    E --> F
    F --> G
    G --> I
    H --> J
    I --> K
    K --> L
    L --> N
    N --> M
    I --> O
    I --> P
    K --> Q
    L --> R
```

### 技術棧詳細說明

**前端技術棧：**

- Vue 3：採用 Composition API 提供響應式使用者介面
- Vuetify：Material Design 元件庫，提供一致的 UI/UX
- Axios：HTTP 客戶端，處理 API 請求和回應
- WebSocket Client：即時通訊客戶端，支援即時更新
- Vite：現代化建置工具，提供快速的開發體驗
- Vue Router：單頁應用路由管理
- Pinia：狀態管理，替代 Vuex

**後端技術棧：**

- FastAPI：高效能 Python 非同步 Web 框架，自動生成 OpenAPI 文件
- PostgreSQL：企業級關聯式資料庫
- SQLAlchemy 2.0：非同步 Python ORM，提供資料庫抽象層
- AsyncPG：高效能非同步 PostgreSQL 驅動程式
- Alembic：資料庫遷移工具
- Pydantic：資料驗證和序列化
- Uvicorn：ASGI 伺服器
- WebSocket：即時雙向通訊支援
- Redis：非同步快取和訊息佇列
- Celery：非同步任務處理

**基礎設施：**

- Kong API Gateway：API 管理和安全控制
- JWT：無狀態身份驗證
- 公司 SSO：統一身份認證
- Redis：快取和 WebSocket 訊息廣播

## 元件與介面

### 前端元件架構

```mermaid
graph TD
    subgraph "頁面層 (Pages)"
        A1[議題列表頁面]
        A2[議題詳情頁面]
        A3[議題建立/編輯頁面]
        A4[使用者設定頁面]
    end

    subgraph "元件層 (Components)"
        B1[議題卡片元件]
        B2[即時留言元件]
        B3[附件上傳元件]
        B4[標籤選擇器]
        B5[狀態選擇器]
        B6[使用者選擇器]
        B7[即時時間軸元件]
        B8[即時通知元件]
    end

    subgraph "服務層 (Services)"
        C1[非同步 API 服務]
        C2[認證服務]
        C3[檔案服務]
        C4[WebSocket 服務]
        C5[通知服務]
    end

    subgraph "狀態管理 (Stores)"
        D1[議題 Store]
        D2[使用者 Store]
        D3[認證 Store]
        D4[WebSocket Store]
        D5[UI Store]
    end

    A1 --> B1
    A2 --> B2
    A2 --> B7
    A3 --> B3
    A3 --> B4
    B2 --> C4
    B7 --> C4
    C1 --> D1
    C4 --> D4
```

### 後端 API 架構

```mermaid
graph TD
    subgraph "路由層 (Routers)"
        A1[議題路由]
        A2[留言路由]
        A3[使用者路由]
        A4[附件路由]
        A5[認證路由]
        A6[WebSocket 路由]
    end

    subgraph "服務層 (Services)"
        B1[非同步議題服務]
        B2[非同步留言服務]
        B3[非同步使用者服務]
        B4[非同步檔案服務]
        B5[通知服務]
        B6[權限服務]
        B7[WebSocket 管理服務]
    end

    subgraph "資料存取層 (Repositories)"
        C1[非同步議題儲存庫]
        C2[非同步留言儲存庫]
        C3[非同步使用者儲存庫]
        C4[非同步標籤儲存庫]
    end

    subgraph "模型層 (Models)"
        D1[議題模型]
        D2[留言模型]
        D3[使用者模型]
        D4[標籤模型]
        D5[附件模型]
    end

    A1 --> B1
    A6 --> B7
    B1 --> C1
    B7 --> C1
    C1 --> D1
```

### 核心 API 端點設計

**議題管理 API（非同步）：**

- `GET /api/v1/issues` - 取得議題列表（支援分頁、篩選、排序）
- `POST /api/v1/issues` - 建立新議題
- `GET /api/v1/issues/{issue_id}` - 取得特定議題詳情
- `PUT /api/v1/issues/{issue_id}` - 更新議題
- `DELETE /api/v1/issues/{issue_id}` - 刪除議題（僅管理員）
- `PATCH /api/v1/issues/{issue_id}/status` - 更新議題狀態
- `PATCH /api/v1/issues/{issue_id}/assign` - 指派議題

**留言系統 API（非同步）：**

- `GET /api/v1/issues/{issue_id}/comments` - 取得議題留言
- `POST /api/v1/issues/{issue_id}/comments` - 新增留言
- `PUT /api/v1/comments/{comment_id}` - 編輯留言
- `DELETE /api/v1/comments/{comment_id}` - 刪除留言
- `POST /api/v1/comments/{comment_id}/replies` - 回覆留言

**WebSocket 端點：**

- `WS /ws/issues/{issue_id}` - 議題即時更新
- `WS /ws/comments/{issue_id}` - 留言即時更新
- `WS /ws/notifications/{user_id}` - 使用者通知

**附件管理 API（非同步）：**

- `POST /api/v1/issues/{issue_id}/attachments` - 上傳附件
- `GET /api/v1/attachments/{attachment_id}` - 下載附件
- `DELETE /api/v1/attachments/{attachment_id}` - 刪除附件

### WebSocket 事件設計

**議題相關事件：**

```json
{
  "type": "issue_updated",
  "data": {
    "issue_id": "uuid",
    "field": "status",
    "old_value": "open",
    "new_value": "closed",
    "user": { "id": "uuid", "name": "使用者名稱" },
    "timestamp": "2024-01-01T12:00:00Z"
  }
}
```

**留言相關事件：**

```json
{
  "type": "comment_added",
  "data": {
    "comment_id": "uuid",
    "issue_id": "uuid",
    "content": "留言內容",
    "author": { "id": "uuid", "name": "作者名稱" },
    "timestamp": "2024-01-01T12:00:00Z"
  }
}
```

**通知事件：**

```json
{
  "type": "notification",
  "data": {
    "id": "uuid",
    "type": "issue_assigned",
    "title": "您被指派了新議題",
    "message": "議題 #123 已指派給您",
    "link": "/issues/123",
    "timestamp": "2024-01-01T12:00:00Z"
  }
}
```

## 資料模型

### 資料庫 ER 圖

```mermaid
erDiagram
    User {
        uuid id PK
        string email UK
        string name
        string avatar_url
        enum role
        datetime created_at
        datetime updated_at
        boolean is_online
        datetime last_seen
    }

    Issue {
        uuid id PK
        string title
        text description
        enum status
        enum priority
        uuid author_id FK
        uuid assignee_id FK
        datetime created_at
        datetime updated_at
        datetime closed_at
    }

    Comment {
        uuid id PK
        uuid issue_id FK
        uuid author_id FK
        uuid parent_id FK
        text content
        datetime created_at
        datetime updated_at
        boolean is_edited
    }

    Tag {
        uuid id PK
        string name UK
        string color
        string description
        datetime created_at
    }

    IssueTag {
        uuid issue_id FK
        uuid tag_id FK
    }

    Attachment {
        uuid id PK
        uuid issue_id FK
        uuid uploaded_by FK
        string filename
        string original_filename
        string mime_type
        integer file_size
        string file_path
        datetime created_at
    }

    IssueHistory {
        uuid id PK
        uuid issue_id FK
        uuid user_id FK
        enum action_type
        json old_values
        json new_values
        datetime created_at
    }

    WebSocketConnection {
        uuid id PK
        uuid user_id FK
        string connection_id
        string room
        datetime connected_at
        datetime last_ping
    }

    User ||--o{ Issue : "authors"
    User ||--o{ Issue : "assigned_to"
    User ||--o{ Comment : "writes"
    Issue ||--o{ Comment : "has"
    Comment ||--o{ Comment : "replies_to"
    Issue ||--o{ IssueTag : "tagged_with"
    Tag ||--o{ IssueTag : "applied_to"
    Issue ||--o{ Attachment : "contains"
    User ||--o{ Attachment : "uploads"
    Issue ||--o{ IssueHistory : "tracks"
    User ||--o{ IssueHistory : "performs"
    User ||--o{ WebSocketConnection : "connects"
```

### 核心資料模型定義（非同步）

**使用者模型 (User)：**

```python
class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(unique=True, index=True)
    name: Mapped[str]
    avatar_url: Mapped[Optional[str]] = mapped_column(default=None)
    role: Mapped[UserRole] = mapped_column(default=UserRole.USER)
    is_online: Mapped[bool] = mapped_column(default=False)
    last_seen: Mapped[datetime] = mapped_column(default_factory=datetime.utcnow)
    created_at: Mapped[datetime] = mapped_column(default_factory=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(default_factory=datetime.utcnow)
```

**議題模型 (Issue)：**

```python
class Issue(Base):
    __tablename__ = "issues"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    status: Mapped[IssueStatus] = mapped_column(default=IssueStatus.OPEN)
    priority: Mapped[IssuePriority] = mapped_column(default=IssuePriority.MEDIUM)
    author_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))
    assignee_id: Mapped[Optional[UUID]] = mapped_column(ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(default_factory=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(default_factory=datetime.utcnow)
    closed_at: Mapped[Optional[datetime]] = mapped_column(default=None)

    # 關聯
    author: Mapped["User"] = relationship("User", foreign_keys=[author_id])
    assignee: Mapped[Optional["User"]] = relationship("User", foreign_keys=[assignee_id])
    comments: Mapped[List["Comment"]] = relationship("Comment", back_populates="issue")
    tags: Mapped[List["Tag"]] = relationship("Tag", secondary="issue_tags")
```

**WebSocket 連線模型：**

```python
class WebSocketConnection(Base):
    __tablename__ = "websocket_connections"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"))
    connection_id: Mapped[str] = mapped_column(unique=True)
    room: Mapped[str]  # 例如: "issue_123" 或 "user_456"
    connected_at: Mapped[datetime] = mapped_column(default_factory=datetime.utcnow)
    last_ping: Mapped[datetime] = mapped_column(default_factory=datetime.utcnow)

    user: Mapped["User"] = relationship("User")
```

### 非同步資料庫操作範例

**非同步議題儲存庫：**

```python
class AsyncIssueRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, issue_data: IssueCreate) -> Issue:
        issue = Issue(**issue_data.dict())
        self.session.add(issue)
        await self.session.commit()
        await self.session.refresh(issue)
        return issue

    async def get_by_id(self, issue_id: UUID) -> Optional[Issue]:
        result = await self.session.execute(
            select(Issue).where(Issue.id == issue_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[Issue]:
        result = await self.session.execute(
            select(Issue).offset(skip).limit(limit)
        )
        return result.scalars().all()
```

## WebSocket 管理

### WebSocket 管理器設計

```python
class WebSocketManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
        self.user_connections: Dict[UUID, List[str]] = {}
        self.room_connections: Dict[str, List[str]] = {}

    async def connect(self, websocket: WebSocket, user_id: UUID, room: str):
        await websocket.accept()
        connection_id = str(uuid4())

        # 儲存連線
        self.active_connections[connection_id] = websocket

        # 使用者連線追蹤
        if user_id not in self.user_connections:
            self.user_connections[user_id] = []
        self.user_connections[user_id].append(connection_id)

        # 房間連線追蹤
        if room not in self.room_connections:
            self.room_connections[room] = []
        self.room_connections[room].append(connection_id)

        # 資料庫記錄
        await self.save_connection(connection_id, user_id, room)

        return connection_id

    async def disconnect(self, connection_id: str):
        # 移除連線
        if connection_id in self.active_connections:
            del self.active_connections[connection_id]

        # 清理追蹤
        for user_connections in self.user_connections.values():
            if connection_id in user_connections:
                user_connections.remove(connection_id)

        for room_connections in self.room_connections.values():
            if connection_id in room_connections:
                room_connections.remove(connection_id)

        # 資料庫清理
        await self.remove_connection(connection_id)

    async def broadcast_to_room(self, room: str, message: dict):
        if room in self.room_connections:
            for connection_id in self.room_connections[room]:
                if connection_id in self.active_connections:
                    websocket = self.active_connections[connection_id]
                    try:
                        await websocket.send_json(message)
                    except:
                        await self.disconnect(connection_id)

    async def send_to_user(self, user_id: UUID, message: dict):
        if user_id in self.user_connections:
            for connection_id in self.user_connections[user_id]:
                if connection_id in self.active_connections:
                    websocket = self.active_connections[connection_id]
                    try:
                        await websocket.send_json(message)
                    except:
                        await self.disconnect(connection_id)
```

### 即時功能實作

**議題更新廣播：**

```python
async def update_issue_with_broadcast(
    issue_id: UUID,
    update_data: IssueUpdate,
    user_id: UUID,
    websocket_manager: WebSocketManager
):
    # 更新議題
    issue = await issue_service.update(issue_id, update_data)

    # 廣播更新事件
    await websocket_manager.broadcast_to_room(
        f"issue_{issue_id}",
        {
            "type": "issue_updated",
            "data": {
                "issue_id": str(issue_id),
                "updates": update_data.dict(exclude_unset=True),
                "user_id": str(user_id),
                "timestamp": datetime.utcnow().isoformat()
            }
        }
    )

    return issue
```

**即時留言：**

```python
async def create_comment_with_broadcast(
    issue_id: UUID,
    comment_data: CommentCreate,
    user_id: UUID,
    websocket_manager: WebSocketManager
):
    # 建立留言
    comment = await comment_service.create(issue_id, comment_data, user_id)

    # 廣播新留言
    await websocket_manager.broadcast_to_room(
        f"issue_{issue_id}",
        {
            "type": "comment_added",
            "data": {
                "comment": comment.dict(),
                "timestamp": datetime.utcnow().isoformat()
            }
        }
    )

    return comment
```

## 錯誤處理

### 非同步錯誤處理策略

**前端錯誤處理：**

1. **WebSocket 錯誤：** 自動重連機制，指數退避策略
2. **非同步 API 錯誤：** Promise 錯誤捕獲和重試機制
3. **網路錯誤：** 使用 Axios 攔截器統一處理
4. **認證錯誤：** 自動重導向至 SSO 登入頁面
5. **即時更新錯誤：** 降級到輪詢模式

**後端錯誤處理：**

1. **非同步例外處理：** 使用 try-catch-finally 模式
2. **資料庫連線錯誤：** 連線池重試和故障轉移
3. **WebSocket 錯誤：** 連線清理和狀態同步
4. **並發錯誤：** 樂觀鎖定和衝突解決
5. **任務佇列錯誤：** 重試機制和死信佇列

### WebSocket 錯誤處理

```python
@app.websocket("/ws/issues/{issue_id}")
async def websocket_endpoint(websocket: WebSocket, issue_id: UUID):
    connection_id = None
    try:
        # 驗證使用者
        user = await authenticate_websocket(websocket)

        # 建立連線
        connection_id = await websocket_manager.connect(
            websocket, user.id, f"issue_{issue_id}"
        )

        while True:
            try:
                # 接收訊息
                data = await websocket.receive_json()
                await handle_websocket_message(data, user.id, issue_id)

            except WebSocketDisconnect:
                break
            except Exception as e:
                await websocket.send_json({
                    "type": "error",
                    "message": str(e)
                })

    except Exception as e:
        if connection_id:
            await websocket_manager.disconnect(connection_id)
        raise
    finally:
        if connection_id:
            await websocket_manager.disconnect(connection_id)
```

## 測試策略

### 非同步測試

**前端測試：**

- 使用 Vitest 測試非同步元件
- WebSocket 連線模擬和測試
- 即時更新功能測試

**後端測試：**

- 使用 pytest-asyncio 進行非同步測試
- WebSocket 端點測試
- 並發操作測試

**WebSocket 測試範例：**

```python
@pytest.mark.asyncio
async def test_websocket_issue_updates():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # 建立 WebSocket 連線
        async with ac.websocket_connect("/ws/issues/123") as websocket:
            # 發送更新
            await update_issue(issue_id="123", data={"status": "closed"})

            # 驗證廣播訊息
            message = await websocket.receive_json()
            assert message["type"] == "issue_updated"
            assert message["data"]["updates"]["status"] == "closed"
```

## 效能最佳化

### 非同步效能最佳化

**前端效能：**

- WebSocket 連線池管理
- 即時更新防抖動
- 虛擬滾動處理大量即時資料

**後端效能：**

- 非同步資料庫連線池
- Redis 快取非同步操作
- WebSocket 訊息批次處理
- 背景任務非同步處理

**資料庫最佳化：**

```python
# 批次查詢最佳化
async def get_issues_with_details(issue_ids: List[UUID]) -> List[Issue]:
    result = await session.execute(
        select(Issue)
        .options(
            selectinload(Issue.author),
            selectinload(Issue.assignee),
            selectinload(Issue.tags),
            selectinload(Issue.comments).selectinload(Comment.author)
        )
        .where(Issue.id.in_(issue_ids))
    )
    return result.scalars().all()
```

## 部署架構

### 非同步部署考量

**容器化部署：**

- FastAPI 非同步應用程式容器
- Redis 容器用於 WebSocket 訊息廣播
- PostgreSQL 容器支援非同步連線
- Nginx 容器支援 WebSocket 代理

**負載平衡：**

- WebSocket 黏性會話配置
- Redis 叢集用於跨實例訊息廣播
- 資料庫讀寫分離

**監控與日誌：**

- WebSocket 連線監控
- 非同步任務效能監控
- 即時系統健康檢查
