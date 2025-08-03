# 系統架構文檔

## 議題追蹤與問題解決系統

### 版本資訊

- **版本**: 1.0
- **建立日期**: 2025 年 1 月
- **架構師**: 系統架構團隊
- **狀態**: 設計階段

---

## 1. C4 模型架構設計

### 1.1 Context Diagram (系統上下文圖)

```mermaid
C4Context
    title 議題追蹤系統 - 系統上下文圖

    Person(employee, "公司員工", "使用系統提出問題、協作解決")
    Person(manager, "專案管理者", "管理任務指派、追蹤進度")
    Person(admin, "系統管理員", "管理系統設定、使用者權限")

    System(issueTracker, "議題追蹤系統", "提供議題管理、協作討論、進度追蹤功能")

    System_Ext(sso, "公司 SSO 系統", "統一身份認證服務")
    System_Ext(email, "郵件系統", "發送通知郵件")
    System_Ext(fileStorage, "檔案儲存系統", "儲存附件檔案")

    Rel(employee, issueTracker, "建立議題、參與討論", "HTTPS/WebSocket")
    Rel(manager, issueTracker, "指派任務、追蹤進度", "HTTPS/WebSocket")
    Rel(admin, issueTracker, "系統管理", "HTTPS")

    Rel(issueTracker, sso, "身份驗證", "HTTPS/JWT")
    Rel(issueTracker, email, "發送通知", "SMTP")
    Rel(issueTracker, fileStorage, "檔案操作", "HTTPS/S3 API")

    UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="2")
```

### 1.2 Container Diagram (容器圖)

```mermaid
C4Container
    title 議題追蹤系統 - 容器圖

    Person(user, "使用者", "公司員工、管理者、系統管理員")

    Container_Boundary(c1, "議題追蹤系統") {
        Container(web, "Web 應用程式", "Vue 3, Vuetify", "提供使用者介面，處理使用者互動")
        Container(api, "API 應用程式", "FastAPI, Python", "提供 REST API 和 WebSocket 服務")
        Container(gateway, "API Gateway", "Kong", "API 路由、認證、限流")
        Container(db, "資料庫", "PostgreSQL", "儲存議題、使用者、留言等資料")
        Container(cache, "快取系統", "Redis", "快取資料、WebSocket 訊息佇列")
        Container(storage, "檔案儲存", "MinIO/S3", "儲存附件檔案")
    }

    System_Ext(sso, "SSO 系統", "身份認證")
    System_Ext(email, "郵件系統", "通知服務")

    Rel(user, web, "使用", "HTTPS")
    Rel(web, gateway, "API 呼叫", "HTTPS/WebSocket")
    Rel(gateway, api, "轉發請求", "HTTP/WebSocket")
    Rel(api, db, "讀寫資料", "SQL/非同步")
    Rel(api, cache, "快取操作", "Redis Protocol")
    Rel(api, storage, "檔案操作", "S3 API")
    Rel(gateway, sso, "身份驗證", "JWT")
    Rel(api, email, "發送郵件", "SMTP")

    UpdateLayoutConfig($c4ShapeInRow="2", $c4BoundaryInRow="1")
```

### 1.3 Component Diagram (元件圖) - API 應用程式

```mermaid
C4Component
    title API 應用程式 - 元件圖

    Container(web, "Web 應用程式", "Vue 3")
    Container(gateway, "API Gateway", "Kong")

    Container_Boundary(api, "API 應用程式") {
        Component(auth, "認證中介軟體", "FastAPI Middleware", "JWT 驗證、權限檢查")
        Component(issueRouter, "議題路由", "FastAPI Router", "議題相關 API 端點")
        Component(commentRouter, "留言路由", "FastAPI Router", "留言相關 API 端點")
        Component(wsRouter, "WebSocket 路由", "FastAPI WebSocket", "即時通訊端點")
        Component(fileRouter, "檔案路由", "FastAPI Router", "附件上傳下載")

        Component(issueService, "議題服務", "Python Service", "議題業務邏輯")
        Component(commentService, "留言服務", "Python Service", "留言業務邏輯")
        Component(userService, "使用者服務", "Python Service", "使用者管理邏輯")
        Component(notificationService, "通知服務", "Python Service", "通知處理邏輯")
        Component(wsManager, "WebSocket 管理器", "Python Service", "WebSocket 連線管理")

        Component(issueRepo, "議題儲存庫", "SQLAlchemy", "議題資料存取")
        Component(commentRepo, "留言儲存庫", "SQLAlchemy", "留言資料存取")
        Component(userRepo, "使用者儲存庫", "SQLAlchemy", "使用者資料存取")
    }

    Container(db, "PostgreSQL", "資料庫")
    Container(cache, "Redis", "快取")
    Container(storage, "MinIO", "檔案儲存")

    Rel(web, gateway, "HTTPS/WS")
    Rel(gateway, auth, "請求驗證")
    Rel(auth, issueRouter, "已驗證請求")
    Rel(auth, commentRouter, "已驗證請求")
    Rel(auth, wsRouter, "WebSocket 驗證")
    Rel(auth, fileRouter, "檔案請求")

    Rel(issueRouter, issueService, "呼叫服務")
    Rel(commentRouter, commentService, "呼叫服務")
    Rel(wsRouter, wsManager, "管理連線")

    Rel(issueService, issueRepo, "資料操作")
    Rel(commentService, commentRepo, "資料操作")
    Rel(wsManager, userService, "使用者資訊")

    Rel(issueRepo, db, "SQL 查詢")
    Rel(commentRepo, db, "SQL 查詢")
    Rel(userRepo, db, "SQL 查詢")
    Rel(wsManager, cache, "訊息佇列")
    Rel(fileRouter, storage, "檔案操作")

    UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")
```

### 1.4 Code Diagram (程式碼圖) - 議題服務

```mermaid
C4Code
    title 議題服務 - 程式碼圖

    Container_Boundary(issueService, "議題服務") {
        Component(issueController, "IssueController", "FastAPI Router", "處理 HTTP 請求")
        Component(issueServiceClass, "IssueService", "Business Logic", "議題業務邏輯")
        Component(issueRepository, "IssueRepository", "Data Access", "資料存取層")
        Component(issueModel, "Issue", "SQLAlchemy Model", "議題資料模型")
        Component(issueSchema, "IssueSchema", "Pydantic Model", "資料驗證模型")
    }

    Rel(issueController, issueServiceClass, "呼叫業務邏輯")
    Rel(issueServiceClass, issueRepository, "資料操作")
    Rel(issueRepository, issueModel, "ORM 操作")
    Rel(issueController, issueSchema, "資料驗證")
    Rel(issueServiceClass, issueSchema, "資料轉換")
```

---

## 2. 詳細系統架構圖

### 2.1 整體系統架構

```mermaid
graph TB
    subgraph "使用者層"
        U1[員工]
        U2[管理者]
        U3[系統管理員]
    end

    subgraph "前端層"
        subgraph "Vue 3 應用程式"
            F1[路由管理<br/>Vue Router]
            F2[狀態管理<br/>Pinia]
            F3[UI 元件<br/>Vuetify]
            F4[HTTP 客戶端<br/>Axios]
            F5[WebSocket 客戶端]
        end
    end

    subgraph "API Gateway 層"
        subgraph "Kong Gateway"
            G1[JWT 認證插件]
            G2[速率限制插件]
            G3[CORS 插件]
            G4[日誌插件]
            G5[WebSocket 代理]
        end
    end

    subgraph "應用程式層"
        subgraph "FastAPI 應用程式"
            A1[認證中介軟體]
            A2[議題路由器]
            A3[留言路由器]
            A4[WebSocket 路由器]
            A5[檔案路由器]
        end

        subgraph "業務邏輯層"
            B1[議題服務]
            B2[留言服務]
            B3[使用者服務]
            B4[通知服務]
            B5[權限服務]
            B6[WebSocket 管理器]
        end

        subgraph "資料存取層"
            D1[議題儲存庫]
            D2[留言儲存庫]
            D3[使用者儲存庫]
            D4[標籤儲存庫]
            D5[附件儲存庫]
        end
    end

    subgraph "資料層"
        DB1[(PostgreSQL<br/>主資料庫)]
        DB2[(Redis<br/>快取/訊息佇列)]
        DB3[(MinIO<br/>檔案儲存)]
    end

    subgraph "外部服務"
        E1[公司 SSO 系統]
        E2[SMTP 郵件服務]
        E3[監控系統]
    end

    %% 連線關係
    U1 --> F1
    U2 --> F1
    U3 --> F1

    F1 --> F2
    F2 --> F3
    F3 --> F4
    F4 --> G1
    F5 --> G5

    G1 --> G2
    G2 --> G3
    G3 --> G4
    G4 --> A1
    G5 --> A4

    A1 --> A2
    A1 --> A3
    A1 --> A4
    A1 --> A5

    A2 --> B1
    A3 --> B2
    A4 --> B6
    A5 --> B4

    B1 --> D1
    B2 --> D2
    B3 --> D3
    B4 --> D4
    B5 --> D5
    B6 --> D1

    D1 --> DB1
    D2 --> DB1
    D3 --> DB1
    D4 --> DB1
    D5 --> DB1

    B6 --> DB2
    B4 --> DB2
    A5 --> DB3

    A1 --> E1
    B4 --> E2
    A1 --> E3
```

### 2.2 資料流架構圖

```mermaid
sequenceDiagram
    participant U as 使用者
    participant W as Web App
    participant G as Kong Gateway
    participant A as FastAPI App
    participant WS as WebSocket Manager
    participant DB as PostgreSQL
    participant R as Redis
    participant SSO as SSO System

    Note over U,SSO: 使用者認證流程
    U->>W: 存取系統
    W->>G: 檢查認證狀態
    G->>SSO: 驗證 JWT Token
    SSO-->>G: 回傳使用者資訊
    G-->>W: 認證成功
    W-->>U: 顯示主頁面

    Note over U,R: 議題建立流程
    U->>W: 建立新議題
    W->>G: POST /api/v1/issues
    G->>A: 轉發請求
    A->>DB: 儲存議題資料
    DB-->>A: 回傳議題 ID
    A->>WS: 廣播議題建立事件
    WS->>R: 發布訊息到相關頻道
    A-->>G: 回傳建立結果
    G-->>W: 回傳 API 回應
    W-->>U: 顯示建立成功

    Note over U,R: 即時留言流程
    U->>W: 建立 WebSocket 連線
    W->>G: WS /ws/issues/{id}
    G->>A: 建立 WebSocket 連線
    A->>WS: 註冊連線
    WS->>R: 加入議題頻道

    U->>W: 發送留言
    W->>A: WebSocket 訊息
    A->>DB: 儲存留言
    A->>WS: 廣播留言事件
    WS->>R: 發布到議題頻道
    R-->>WS: 廣播給所有訂閱者
    WS-->>W: 推送即時更新
    W-->>U: 顯示新留言
```

### 2.3 部署架構圖

```mermaid
graph TB
    subgraph "負載平衡層"
        LB[Nginx Load Balancer<br/>SSL 終止]
    end

    subgraph "應用程式層"
        subgraph "Web 服務"
            W1[Vue App Instance 1]
            W2[Vue App Instance 2]
        end

        subgraph "API 服務"
            A1[FastAPI Instance 1<br/>Port 8001]
            A2[FastAPI Instance 2<br/>Port 8002]
            A3[FastAPI Instance 3<br/>Port 8003]
        end

        subgraph "Gateway 服務"
            G1[Kong Gateway 1]
            G2[Kong Gateway 2]
        end
    end

    subgraph "資料層"
        subgraph "資料庫叢集"
            DB1[(PostgreSQL Master)]
            DB2[(PostgreSQL Replica 1)]
            DB3[(PostgreSQL Replica 2)]
        end

        subgraph "快取叢集"
            R1[(Redis Master)]
            R2[(Redis Replica 1)]
            R3[(Redis Replica 2)]
        end

        subgraph "檔案儲存"
            S1[MinIO Node 1]
            S2[MinIO Node 2]
            S3[MinIO Node 3]
        end
    end

    subgraph "監控層"
        M1[Prometheus]
        M2[Grafana]
        M3[ELK Stack]
    end

    %% 連線關係
    LB --> W1
    LB --> W2
    LB --> G1
    LB --> G2

    G1 --> A1
    G1 --> A2
    G2 --> A2
    G2 --> A3

    A1 --> DB1
    A2 --> DB1
    A3 --> DB1

    DB1 --> DB2
    DB1 --> DB3

    A1 --> R1
    A2 --> R1
    A3 --> R1

    R1 --> R2
    R1 --> R3

    A1 --> S1
    A2 --> S2
    A3 --> S3

    A1 --> M1
    A2 --> M1
    A3 --> M1
    M1 --> M2
    M1 --> M3
```

---

## 3. 微服務架構設計

### 3.1 服務分解圖

```mermaid
graph TB
    subgraph "前端服務"
        FE[Web Frontend<br/>Vue 3 + Vuetify]
    end

    subgraph "API Gateway"
        GW[Kong Gateway<br/>路由 + 認證 + 限流]
    end

    subgraph "核心服務"
        IS[議題服務<br/>Issue Service]
        CS[留言服務<br/>Comment Service]
        US[使用者服務<br/>User Service]
        NS[通知服務<br/>Notification Service]
        FS[檔案服務<br/>File Service]
        WS[WebSocket 服務<br/>Real-time Service]
    end

    subgraph "資料服務"
        DB1[(議題資料庫<br/>PostgreSQL)]
        DB2[(使用者資料庫<br/>PostgreSQL)]
        DB3[(快取<br/>Redis)]
        DB4[(檔案儲存<br/>MinIO)]
    end

    subgraph "外部服務"
        SSO[SSO 認證服務]
        MAIL[郵件服務]
    end

    %% 服務間通訊
    FE --> GW
    GW --> IS
    GW --> CS
    GW --> US
    GW --> NS
    GW --> FS
    GW --> WS

    IS --> DB1
    CS --> DB1
    US --> DB2
    WS --> DB3
    FS --> DB4

    IS --> NS
    CS --> NS
    NS --> MAIL
    GW --> SSO

    %% 服務間事件通訊
    IS -.->|事件| WS
    CS -.->|事件| WS
    US -.->|事件| WS
```

### 3.2 事件驅動架構

```mermaid
graph TB
    subgraph "事件生產者"
        IS[議題服務]
        CS[留言服務]
        US[使用者服務]
    end

    subgraph "事件匯流排"
        EB[Redis Streams<br/>事件匯流排]
    end

    subgraph "事件消費者"
        NS[通知服務]
        WS[WebSocket 服務]
        AS[分析服務]
        LS[日誌服務]
    end

    %% 事件流
    IS -->|IssueCreated<br/>IssueUpdated<br/>IssueAssigned| EB
    CS -->|CommentAdded<br/>CommentUpdated<br/>CommentDeleted| EB
    US -->|UserLoggedIn<br/>UserUpdated| EB

    EB -->|訂閱事件| NS
    EB -->|訂閱事件| WS
    EB -->|訂閱事件| AS
    EB -->|訂閱事件| LS

    %% 事件處理結果
    NS -->|發送通知| MAIL[郵件服務]
    WS -->|即時推送| CLIENT[客戶端]
    AS -->|統計分析| METRICS[指標系統]
    LS -->|日誌記錄| LOG[日誌系統]
```

---

## 4. 安全架構設計

### 4.1 安全層級圖

```mermaid
graph TB
    subgraph "網路安全層"
        WAF[Web Application Firewall]
        SSL[SSL/TLS 加密]
        DDoS[DDoS 防護]
    end

    subgraph "應用程式安全層"
        AUTH[JWT 認證]
        AUTHZ[權限控制]
        RATE[速率限制]
        CORS[CORS 政策]
    end

    subgraph "資料安全層"
        ENCRYPT[資料加密]
        BACKUP[資料備份]
        AUDIT[稽核日誌]
    end

    subgraph "基礎設施安全層"
        VPC[虛擬私有雲]
        FW[防火牆規則]
        MONITOR[安全監控]
    end

    %% 安全流程
    WAF --> SSL
    SSL --> DDoS
    DDoS --> AUTH
    AUTH --> AUTHZ
    AUTHZ --> RATE
    RATE --> CORS
    CORS --> ENCRYPT
    ENCRYPT --> BACKUP
    BACKUP --> AUDIT
    AUDIT --> VPC
    VPC --> FW
    FW --> MONITOR
```

### 4.2 認證授權流程

```mermaid
sequenceDiagram
    participant U as 使用者
    participant W as Web App
    participant G as Kong Gateway
    participant A as API Service
    participant SSO as SSO Service
    participant DB as Database

    Note over U,DB: 完整認證授權流程

    U->>W: 1. 存取受保護資源
    W->>W: 2. 檢查本地 Token
    alt Token 不存在或過期
        W->>SSO: 3. 重導向至 SSO 登入
        SSO->>U: 4. 顯示登入頁面
        U->>SSO: 5. 輸入認證資訊
        SSO->>SSO: 6. 驗證使用者
        SSO->>W: 7. 回傳 JWT Token
        W->>W: 8. 儲存 Token
    end

    W->>G: 9. API 請求 + JWT Token
    G->>G: 10. 驗證 JWT 簽章
    G->>SSO: 11. 驗證 Token 有效性
    SSO-->>G: 12. Token 驗證結果

    alt Token 有效
        G->>A: 13. 轉發請求 + 使用者資訊
        A->>A: 14. 檢查資源權限
        alt 有權限
            A->>DB: 15. 執行資料操作
            DB-->>A: 16. 回傳資料
            A-->>G: 17. 回傳成功結果
        else 無權限
            A-->>G: 17. 回傳 403 Forbidden
        end
        G-->>W: 18. 回傳 API 結果
    else Token 無效
        G-->>W: 18. 回傳 401 Unauthorized
        W->>SSO: 19. 重導向至登入頁面
    end

    W-->>U: 20. 顯示結果或登入頁面
```

---

## 5. 效能架構設計

### 5.1 快取策略架構

```mermaid
graph TB
    subgraph "客戶端快取"
        BC[瀏覽器快取]
        LC[本地儲存]
    end

    subgraph "CDN 快取"
        CDN[內容分發網路]
    end

    subgraph "應用程式快取"
        AC[應用程式記憶體快取]
        RC[Redis 分散式快取]
    end

    subgraph "資料庫快取"
        QC[查詢結果快取]
        CC[連線池快取]
    end

    subgraph "資料來源"
        DB[(PostgreSQL)]
        FS[(檔案系統)]
    end

    %% 快取層級
    BC --> CDN
    LC --> CDN
    CDN --> AC
    AC --> RC
    RC --> QC
    QC --> CC
    CC --> DB
    CDN --> FS

    %% 快取策略標註
    BC -.->|靜態資源<br/>24小時| BC
    CDN -.->|靜態檔案<br/>7天| CDN
    AC -.->|熱點資料<br/>1小時| AC
    RC -.->|會話資料<br/>30分鐘| RC
    QC -.->|查詢結果<br/>5分鐘| QC
```

### 5.2 負載平衡架構

```mermaid
graph TB
    subgraph "DNS 負載平衡"
        DNS[DNS Round Robin]
    end

    subgraph "L7 負載平衡"
        ALB[Application Load Balancer<br/>Nginx/HAProxy]
    end

    subgraph "應用程式實例"
        A1[API Instance 1]
        A2[API Instance 2]
        A3[API Instance 3]
        A4[API Instance 4]
    end

    subgraph "資料庫負載平衡"
        DBM[(Master DB)]
        DBR1[(Read Replica 1)]
        DBR2[(Read Replica 2)]
    end

    subgraph "快取叢集"
        R1[(Redis Master)]
        R2[(Redis Replica)]
    end

    %% 負載分配
    DNS --> ALB
    ALB --> A1
    ALB --> A2
    ALB --> A3
    ALB --> A4

    %% 資料庫讀寫分離
    A1 -->|寫入| DBM
    A2 -->|寫入| DBM
    A3 -->|讀取| DBR1
    A4 -->|讀取| DBR2

    DBM --> DBR1
    DBM --> DBR2

    %% 快取存取
    A1 --> R1
    A2 --> R1
    A3 --> R2
    A4 --> R2

    R1 --> R2
```

---

## 6. 監控與可觀測性架構

### 6.1 監控架構圖

```mermaid
graph TB
    subgraph "應用程式層"
        APP1[API Service 1]
        APP2[API Service 2]
        APP3[WebSocket Service]
        APP4[Web Frontend]
    end

    subgraph "指標收集"
        PROM[Prometheus Server]
        EXPO[Application Exporters]
        NODE[Node Exporters]
    end

    subgraph "日誌收集"
        FLUENTD[Fluentd/Fluent Bit]
        ELASTIC[Elasticsearch]
        KIBANA[Kibana]
    end

    subgraph "追蹤系統"
        JAEGER[Jaeger]
        OTEL[OpenTelemetry]
    end

    subgraph "告警系統"
        ALERT[Alertmanager]
        SLACK[Slack 通知]
        EMAIL[郵件通知]
    end

    subgraph "視覺化"
        GRAFANA[Grafana Dashboard]
    end

    %% 資料流
    APP1 --> EXPO
    APP2 --> EXPO
    APP3 --> EXPO
    APP4 --> EXPO

    EXPO --> PROM
    NODE --> PROM

    APP1 --> FLUENTD
    APP2 --> FLUENTD
    APP3 --> FLUENTD
    FLUENTD --> ELASTIC
    ELASTIC --> KIBANA

    APP1 --> OTEL
    APP2 --> OTEL
    APP3 --> OTEL
    OTEL --> JAEGER

    PROM --> GRAFANA
    PROM --> ALERT
    ALERT --> SLACK
    ALERT --> EMAIL
```

### 6.2 健康檢查架構

```mermaid
graph TB
    subgraph "健康檢查端點"
        HC1[/health - 基本健康檢查]
        HC2[/health/ready - 就緒檢查]
        HC3[/health/live - 存活檢查]
        HC4[/health/deep - 深度檢查]
    end

    subgraph "檢查項目"
        DB_CHECK[資料庫連線檢查]
        REDIS_CHECK[Redis 連線檢查]
        DISK_CHECK[磁碟空間檢查]
        MEMORY_CHECK[記憶體使用檢查]
        API_CHECK[外部 API 檢查]
    end

    subgraph "監控系統"
        K8S[Kubernetes Probes]
        MONITOR[監控告警]
        LB[負載平衡器]
    end

    %% 健康檢查流程
    HC1 --> DB_CHECK
    HC2 --> REDIS_CHECK
    HC3 --> MEMORY_CHECK
    HC4 --> DISK_CHECK
    HC4 --> API_CHECK

    K8S --> HC2
    K8S --> HC3
    MONITOR --> HC1
    LB --> HC1
```

---

## 7. 災難恢復架構

### 7.1 備份策略架構

```mermaid
graph TB
    subgraph "生產環境"
        PROD_DB[(生產資料庫)]
        PROD_FILES[生產檔案]
        PROD_CONFIG[設定檔案]
    end

    subgraph "備份系統"
        DAILY[每日備份]
        WEEKLY[每週備份]
        MONTHLY[每月備份]
        REALTIME[即時備份]
    end

    subgraph "備份儲存"
        LOCAL[本地備份儲存]
        CLOUD[雲端備份儲存]
        OFFSITE[異地備份儲存]
    end

    subgraph "恢復測試"
        TEST_ENV[測試環境]
        VERIFY[備份驗證]
        RESTORE[恢復測試]
    end

    %% 備份流程
    PROD_DB --> DAILY
    PROD_DB --> REALTIME
    PROD_FILES --> WEEKLY
    PROD_CONFIG --> MONTHLY

    DAILY --> LOCAL
    WEEKLY --> CLOUD
    MONTHLY --> OFFSITE
    REALTIME --> CLOUD

    LOCAL --> TEST_ENV
    CLOUD --> VERIFY
    OFFSITE --> RESTORE
```

### 7.2 故障轉移架構

```mermaid
graph TB
    subgraph "主要資料中心"
        PRIMARY[主要服務]
        PRIMARY_DB[(主要資料庫)]
        PRIMARY_LB[主要負載平衡器]
    end

    subgraph "備用資料中心"
        SECONDARY[備用服務]
        SECONDARY_DB[(備用資料庫)]
        SECONDARY_LB[備用負載平衡器]
    end

    subgraph "故障檢測"
        HEALTH_CHECK[健康檢查]
        MONITOR[監控系統]
        ALERT[告警系統]
    end

    subgraph "流量切換"
        DNS_SWITCH[DNS 切換]
        TRAFFIC_MANAGER[流量管理器]
    end

    %% 正常運作
    PRIMARY_LB --> PRIMARY
    PRIMARY --> PRIMARY_DB

    %% 資料同步
    PRIMARY_DB -.->|即時同步| SECONDARY_DB

    %% 故障檢測
    HEALTH_CHECK --> PRIMARY
    HEALTH_CHECK --> SECONDARY
    MONITOR --> ALERT

    %% 故障轉移
    ALERT --> DNS_SWITCH
    DNS_SWITCH --> TRAFFIC_MANAGER
    TRAFFIC_MANAGER --> SECONDARY_LB
    SECONDARY_LB --> SECONDARY
    SECONDARY --> SECONDARY_DB
```

---

## 8. 部署與 DevOps 架構

### 8.1 CI/CD 流水線架構

```mermaid
graph LR
    subgraph "開發階段"
        DEV[開發者]
        GIT[Git Repository]
        PR[Pull Request]
    end

    subgraph "CI 流水線"
        BUILD[建置]
        TEST[測試]
        SCAN[安全掃描]
        PACKAGE[打包]
    end

    subgraph "CD 流水線"
        DEV_DEPLOY[開發環境部署]
        STAGING_DEPLOY[測試環境部署]
        PROD_DEPLOY[生產環境部署]
    end

    subgraph "環境"
        DEV_ENV[開發環境]
        STAGING_ENV[測試環境]
        PROD_ENV[生產環境]
    end

    %% CI/CD 流程
    DEV --> GIT
    GIT --> PR
    PR --> BUILD
    BUILD --> TEST
    TEST --> SCAN
    SCAN --> PACKAGE
    PACKAGE --> DEV_DEPLOY
    DEV_DEPLOY --> DEV_ENV
    DEV_ENV --> STAGING_DEPLOY
    STAGING_DEPLOY --> STAGING_ENV
    STAGING_ENV --> PROD_DEPLOY
    PROD_DEPLOY --> PROD_ENV
```

### 8.2 容器化部署架構

```mermaid
graph TB
    subgraph "開發環境"
        DEV_DOCKER[Docker Compose]
        DEV_SERVICES[本地服務]
    end

    subgraph "容器註冊表"
        REGISTRY[Docker Registry]
        IMAGES[容器映像]
    end

    subgraph "Kubernetes 叢集"
        subgraph "命名空間"
            NS_DEV[development]
            NS_STAGING[staging]
            NS_PROD[production]
        end

        subgraph "工作負載"
            DEPLOY[Deployments]
            SVC[Services]
            INGRESS[Ingress]
            CONFIG[ConfigMaps]
            SECRET[Secrets]
        end
    end

    subgraph "監控"
        PROMETHEUS[Prometheus]
        GRAFANA[Grafana]
    end

    %% 部署流程
    DEV_DOCKER --> REGISTRY
    DEV_SERVICES --> IMAGES
    REGISTRY --> NS_DEV
    REGISTRY --> NS_STAGING
    REGISTRY --> NS_PROD

    NS_DEV --> DEPLOY
    NS_STAGING --> DEPLOY
    NS_PROD --> DEPLOY

    DEPLOY --> SVC
    SVC --> INGRESS
    CONFIG --> DEPLOY
    SECRET --> DEPLOY

    DEPLOY --> PROMETHEUS
    PROMETHEUS --> GRAFANA
```

---

## 9. 總結

本系統架構文檔提供了議題追蹤與問題解決系統的完整架構設計，包含：

### 9.1 架構特點

- **模組化設計**: 採用微服務架構，各服務職責清晰
- **高可用性**: 多層級備援和故障轉移機制
- **可擴展性**: 水平擴展能力和負載平衡
- **安全性**: 多層級安全防護和權限控制
- **可觀測性**: 完整的監控、日誌和追蹤系統

### 9.2 技術選型理由

- **Vue 3**: 現代化前端框架，提供良好的開發體驗
- **FastAPI**: 高效能 Python 框架，自動生成 API 文檔
- **PostgreSQL**: 企業級關聯式資料庫，支援複雜查詢
- **Redis**: 高效能快取和訊息佇列
- **Kong**: 功能完整的 API Gateway 解決方案

### 9.3 部署建議

- **容器化部署**: 使用 Docker 和 Kubernetes
- **雲端原生**: 充分利用雲端服務的彈性和可靠性
- **自動化運維**: 完整的 CI/CD 流水線和監控告警

此架構設計確保系統能夠滿足企業級應用的需求，同時具備良好的維護性和擴展性。
