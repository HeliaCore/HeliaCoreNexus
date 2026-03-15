# Demo Sandbox API

為客戶評估提供隔離的 Demo 環境，無需安裝任何基礎設施。

## 建立 Demo Sandbox

```
POST /v1/demo/start
```

**Request:**

```json
{
  "company_name": "Acme Corp",
  "scenario": "it-helpdesk"
}
```

**Response (201):**

```json
{
  "tenant_id": "demo-a1b2c3d4",
  "api_key": "dk_live_...",
  "dashboard_url": "https://agents.heliacore.com/app/?tenant=demo-a1b2c3d4",
  "api_base": "https://agents.heliacore.com/v1",
  "expires_at": "2026-03-18T10:00:00Z",
  "agents": [
    {"name": "Atlas", "role": "Task Coordinator"},
    {"name": "Nova", "role": "Customer Service"},
    {"name": "Sage", "role": "Knowledge Expert"},
    {"name": "Forge", "role": "Document Creator"},
    {"name": "Sentinel", "role": "Quality Reviewer"}
  ]
}
```

## Sandbox 狀態

```
GET /v1/demo/{tenant_id}/status
```

```json
{
  "tenant_id": "demo-a1b2c3d4",
  "status": "running",
  "created_at": "2026-03-15T10:00:00Z",
  "expires_at": "2026-03-18T10:00:00Z",
  "usage": {
    "tasks_submitted": 12,
    "messages_sent": 45,
    "api_calls": 230
  }
}
```

## 重置 Sandbox

```
POST /v1/demo/{tenant_id}/reset
```

將 Sandbox 重置為初始狀態（清除所有任務、對話、檔案）。

## 刪除 Sandbox

```
DELETE /v1/demo/{tenant_id}
```

提前釋放資源。Sandbox 也會在 72 小時後自動清除。

## 載入 Demo 情境

```
POST /v1/demo/{tenant_id}/scenario
```

```json
{
  "scenario_id": "export-inquiry",
  "auto_play": true
}
```

**可用情境：**

| 情境 ID | 名稱 | 時長 | 展示重點 |
|---------|------|------|---------|
| `it-helpdesk` | IT 服務台 | 30 秒 | 自動解決 + 人工升級 |
| `export-inquiry` | 外銷詢單 | 55 秒 | 5 Agent 流水線協作 |
| `collab-session` | 策略討論 | 45 秒 | 多輪協作會議 |
| `error-recovery` | 故障恢復 | 30 秒 | Agent 故障自動切換 |

## 限制

| 項目 | Demo 限制 |
|------|----------|
| 最大 Sandbox 數 | 50 |
| 每 Sandbox 存活時間 | 72 小時 |
| API 呼叫限流 | 30 次/分鐘 |
| 同時任務數 | 3 |
| 檔案上傳 | 10 MB/檔 |
