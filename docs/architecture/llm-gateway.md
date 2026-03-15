# LLM 閘道

多模型智能路由引擎，提供統一 API 介面，自動處理容錯切換與負載分配。

## 設計目標

| 目標 | 說明 |
|------|------|
| **統一介面** | OpenAI 相容 API，任何 LLM 透過同一端點使用 |
| **健康感知** | 自動偵測後端狀態，異常時切換到備援 |
| **池隔離** | 平台內部用途與 Agent 用途使用不同的模型池 |
| **成本追蹤** | 每次呼叫記錄 token 用量 |

## 架構

```
API 請求 (POST /v1/llm/chat)
  │
  ├── X-LLM-Purpose: platform → 平台池
  └── X-LLM-Purpose: agent    → Agent 池
  │
  ▼
┌─────────────────────┐
│    LLM Router       │
│                     │
│  1. 檢查後端健康    │
│  2. 選擇可用後端    │
│  3. 容錯切換        │
└────────┬────────────┘
         │
    ┌────┼────┐
    ▼    ▼    ▼
  主要  備援  第三備援
  模型  模型  模型
```

## 池隔離

為什麼需要池隔離？避免 Agent 的大量請求影響平台內部的關鍵操作（如任務編排、品質評估）。

| 池 | 用途 | 呼叫者 |
|----|------|--------|
| **platform** | 平台內部 | 任務編排器、品質評估、協作摘要 |
| **agent** | Agent 使用 | 各 Agent 的 LLM 推理請求 |
| **all** | 通用 | 兩種用途皆可使用 |

## 容錯切換

```
請求 → 主要模型
         │
         ├── 成功 → 回傳結果
         │
         └── 失敗/超時 → 備援模型
                          │
                          ├── 成功 → 回傳結果
                          │
                          └── 失敗 → 第三備援
                                      │
                                      ├── 成功 → 回傳結果
                                      │
                                      └── 失敗 → 503 錯誤
```

## 串流支援

設定 `stream: true` 可獲得 Server-Sent Events 串流回應：

```bash
curl -N -X POST http://localhost:8080/v1/llm/chat \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"你好"}],"stream":true}'
```

回應格式與 OpenAI API 完全相容。

## 監控

```bash
# 後端健康狀態
GET /v1/llm/health

# 使用統計
GET /v1/llm/stats
```
