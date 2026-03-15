# AgentVerse 視覺化平台

AgentVerse 是 HeliaCoreNexus 的視覺化治理介面，提供三種互補的視角來監控與管理 AI 數位員工團隊。

## 三模式介面

### Lore 模式（2.5D 等角辦公室）

以等角投影呈現虛擬辦公室場景：

- Agent 以角色化造型呈現（獨特外貌、服裝、配件）
- 狀態即時顯示（顏色環、任務卡片、進度條）
- Agent 在辦公室中自主移動
- 點擊 Agent 可檢視任務詳情、直接介入

**適用場景**：直覺式狀態總覽、日常監控

### Render 模式（擬真 3D 場景）

高擬真度 3D 辦公場景：

- 玻璃隔間、城市夜景窗戶
- 精細家具與擬人 Agent 模型
- 進度弧光環與動態動畫
- 支援多種攝影機角度

**適用場景**：簡報展示、客戶 Demo、沉浸式體驗

### Grid 模式（營運儀表板）

多面板指揮中心：

- KPI 看板（完成率、處理時間、佇列深度）
- 工作流列表（所有任務即時狀態）
- 提案投票面板
- 事件時間線
- 任務派工表單

**適用場景**：任務管理、KPI 追蹤、營運監控

## 即時資料同步

AgentVerse 透過 WebSocket 即時接收平台狀態更新：

```
HeliaCoreNexus 平台
  │
  │ 每 100ms 批次推送
  ▼
AgentVerse Backend（狀態融合）
  │
  │ WebSocket
  ▼
AgentVerse Frontend（即時渲染）
```

## 三軸狀態融合

三個獨立狀態軸融合為統一的 Agent 狀態顯示：

| 軸 | 來源 | 值域 |
|----|------|------|
| **健康** | Agent Registry | UP / DOWN / DEGRADED |
| **出席** | Consensus Presence | IDLE / BUSY / FOCUS / OFFLINE |
| **任務** | Task Board | CLAIMED / IN_PROGRESS / COMPLETED |

融合結果對應不同的 3D 動畫與顏色：

| 狀態 | 動畫 | 顏色 |
|------|------|------|
| IDLE | 緩慢呼吸 | 灰色靜態環 |
| EXECUTING | 快速工作 | 綠色進度環 |
| COLLABORATING | 雙臂擺動 | 紫色雙環 |
| ERROR | 震動 | 紅色快閃 |
| OFFLINE | 完全靜止 | 無環 |

## 存取

```
# AgentVerse Dashboard
http://localhost:8080/app/

# 支援鍵盤操控
# ↑↓←→ 平移 | +/- 縮放 | 滑鼠拖曳 | 滾輪縮放
```
