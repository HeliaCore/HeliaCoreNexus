# HeliaCoreNexus

**企業級 AI 數位員工平台** — 編排、治理、視覺化管理您的 AI Agent 團隊，具備企業級安全性與 Human-in-the-Loop 控制。

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)

[English](README.md) | **繁體中文**

---

## HeliaCoreNexus 是什麼？

HeliaCoreNexus 是一套可部署的企業級 AI 數位員工平台，超越單一聊天機器人，提供：

- **多 Agent 編排** — 透過 [A2A 協議](https://github.com/google/A2A) 協調 AI Agent 團隊，八階段任務生命週期與智能路由
- **協作會議 (CollabSession)** — 多 Agent 深度討論，品質閘門、發言人報告、動態故障偵測
- **Human-in-the-Loop 治理** — 三道人工審批檢查點，確保 AI 不會在關鍵決策上自主行動
- **3D 視覺化 (AgentVerse)** — 在 2.5D 等角辦公室、擬真 3D 場景或營運儀表板中監控數位員工
- **企業通訊整合** — 連接 Microsoft Teams、Slack、LINE、Google Workspace
- **企業級 RAG** — 混合檢索（語意 + 關鍵字 + 知識圖譜）、時序分析、文件匯入含 OCR
- **LLM 閘道** — 多模型智能路由與健康感知容錯切換

## 快速開始

```bash
# 安裝
pip install heliacore-nexus-core

# 啟動 Demo 模式（無需外部依賴）
heliacore demo

# 開啟儀表板
open http://localhost:8080/app/

# 開啟 API 文件
open http://localhost:8080/docs
```

## 系統架構

```
                    企業用戶
                       |
          [Teams / Slack / LINE / Google]
                       |
                  通道適配器
                       |
  +--------------------v--------------------+
  |         HeliaCoreNexus 平台             |
  |                                         |
  |  +----------+  +----------+  +-------+  |
  |  | 登錄中心 |  |  A2A     |  |  LLM  |  |
  |  | Agent    |  |  閘道    |  | 閘道  |  |
  |  | 探索     |  |  路由    |  | 多模型|  |
  |  +----------+  +----------+  +-------+  |
  |                                         |
  |  +-------------+  +---------+           |
  |  |  任務編排器  |  | 共識    |           |
  |  |  八階段生命  |  | 協作    |           |
  |  |  週期管理    |  | 會議    |           |
  |  +-------------+  +---------+           |
  |                                         |
  |  +---------+  +--------+  +---------+   |
  |  |  RBAC   |  | 稽核   |  |  PII    |   |
  |  |  權限   |  | 日誌   |  |  保護   |   |
  |  +---------+  +--------+  +---------+   |
  +--------------------+--------------------+
                       |
        +------+------+------+------+
        |      |      |      |      |
      Agent  Agent  Agent  Agent  Agent
      (A2A)  (A2A)  (A2A)  (A2A)  (A2A)
```

## 任務生命週期

每個任務經過八個階段，包含人工審批檢查點：

```
接收 → 預檢 → 等待確認 → 排隊 → 派工 → 執行中 → 審閱 → 完成
                ^                                   ^
           人工確認                             人工審閱
           任務範圍                             產出品質
```

## 應用場景

| 場景 | 說明 | 指南 |
|------|------|------|
| IT 服務台 | VPN/帳號復原自動化，含人工升級 | [指南](docs/use-cases/it-helpdesk.md) |
| 外銷報價 | 五 Agent 流水線：詢單→規格→報價→回信→追蹤 | [指南](docs/use-cases/export-quotation.md) |
| 策略討論 | 多 Agent 六輪以上深度討論與收斂 | [指南](docs/use-cases/collab-session.md) |
| 客戶服務 | 透過 LINE/Teams 的知識型 AI 客服 | [指南](docs/use-cases/customer-service.md) |
| 文件審閱 | 法律/財務/技術三方多視角審查 | [指南](docs/use-cases/document-review.md) |
| 知識助理 | 企業 RAG 混合搜尋 + 知識圖譜 | [指南](docs/use-cases/knowledge-assistant.md) |

## 企業通訊整合

連接您團隊日常使用的工具：

| 平台 | 狀態 | 驗證方式 |
|------|------|---------|
| Microsoft Teams | 支援 | Azure AD Bot Framework |
| Slack | 支援 | OAuth2 + Events API |
| LINE | 支援 | Channel Secret + Access Token |
| Google Workspace | 支援 | Service Account |

## 企業級 RAG

強大的知識檢索引擎，三路混合搜尋：

```
語意搜尋 (Vector)     權重: 0.5    → 按意義找文件
  +
全文搜尋 (Full-Text)  權重: 0.3    → 精確關鍵字匹配
  +
知識圖譜 (KG)         權重: 0.2    → 實體關係推理
  ─────────────────────────────
  = RRF 融合排序 → 最終結果
```

**進階功能：**
- **時序型 RAG** — 實體時間軸追蹤、事件分析、敘事摘要生成
- **文件匯入** — PDF OCR、表格提取、圖形辨識、自動實體抽取
- **品質評估** — 準確性、完整性、相關性、忠實度多維度評分
- **知識圖譜** — 實體三元組建立、多跳推理查詢

## AgentVerse 儀表板

三種視覺化模式監控您的數位員工：

| 模式 | 視圖 | 適用場景 |
|------|------|---------|
| **Lore** | 2.5D 等角辦公室 | 直覺式狀態總覽 |
| **Render** | 擬真 3D 場景 | 簡報與 Demo 展示 |
| **Grid** | 營運儀表板 | 任務管理與 KPI |

## 安裝方式

### pip（推薦）
```bash
pip install heliacore-nexus-core          # 核心平台
pip install heliacore-nexus-core[all]     # 全部功能
```

### Docker
```bash
docker compose up                         # 完整架構
docker compose -f docker-compose.demo.yml up  # Demo 模式
```

### 從原始碼
```bash
git clone https://github.com/heliacore/HeliaCoreNexus
cd HeliaCoreNexus
make dev
```

## API 端點概覽

```
GET    /v1/agents                    # 列出已註冊 Agent
POST   /v1/tasks                     # 提交任務
POST   /v1/gateway/send/{agent}      # 傳送訊息給 Agent
POST   /v1/collab/sessions           # 建立協作會議
POST   /v1/chat                      # 直接對話
POST   /v1/rag/query                 # 企業 RAG 查詢（混合搜尋）
POST   /v1/rag/upload                # 文件匯入（PDF、DOCX、圖片）
POST   /v1/rag/temporal              # 時間軸與時序分析
POST   /v1/channels/{provider}/webhook  # 通道 Webhook
GET    /health                       # 系統健康檢查
```

完整 API 文件請見 [docs/api-reference/](docs/api-reference/)。

## 設定

所有設定透過環境變數（`HELIACORE_` 前綴）或 `.env` 檔案：

```env
HELIACORE_MODE=demo              # "full" 或 "demo"
HELIACORE_HOST=0.0.0.0
HELIACORE_PORT=8080
HELIACORE_CHANNELS_ENABLED=true
HELIACORE_API_KEY=your-secret-key
HELIACORE_PUBLIC_DOMAIN=agents.heliacore.com
```

## 授權

Apache License 2.0 — 詳見 [LICENSE](LICENSE)。

---

由 [Heliacore](https://heliacore.com) 打造 — 推論時代的 AI 能力流通網路。
