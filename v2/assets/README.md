# Assets — 替換清單 / Replacement Checklist

**畫面上的每一張圖、每一支影片都來自 `assets/images/launcher/`，沒有任何佔位。**
六個 rail 的標題、順序、卡片清單、尺寸、間距完全照 Figma Template 節點
[`1291:12774`](https://www.figma.com/design/iCFS0bIew8BO4Db3sFgJ8e/claude_working?node-id=1291-12774)，
沒有自己加減。

---

## icons/ — 空的，不需要檔案

工具格 icon、nav icon、logo、credit coin、HOT badge、New Project 的 ⊕ 全部從 Figma
`ycv_new_library` 以 `exportAsync({format:'SVG_STRING'})` 匯出，**inline 寫在 HTML 裡**
（skill §2.7 / §4B：縮放框內的向量一律 inline，用 `<img src="*.svg">` 會糊掉）。
要換 icon 改 HTML 裡 `ICON` / `TILE_SVG` 的字串即可。

**例外**：工具格第 11 格「AI MV」用的是 `images/launcher/icon_ai_mv.png`（512×512，
顯示在 30px，約 17×，夠銳利）。

---

## images/launcher/ — 六個 rail

每個項目都是 **`<名稱>.jpg`（poster）+ `<名稱>.mp4`（clip）** 一組，檔名＝卡片上的文字。
加一張卡：把兩個檔丟進資料夾，再把名稱加進 HTML 裡 `SECTIONS` 對應的 `items` 陣列。

| # | Figma sec_tt | 資料夾 | 卡數 | 卡片 | 間距 |
|---|---|---|---|---|---|
| 1 | **AI Tools** | `AI Tools/` | 12 | 90×120 圖 + 下方標題 | 8 |
|   | *(分隔線)* | | | | |
| 2 | **🧙‍♀️ Get Spooktacular!** | `Category_ 13601600 - 🎬 Text to video motion prompter/` | 16 | 286×161 圖 + **標題壓在圖上** | 10 |
| 3 | **🕺 Dance Moves**（有 See all） | `04_Category_ 13601645 - 🕺 Dance Moves/` | 13 | 90×120 | 10 |
| 4 | **Trending 🪄👻** | `02_Category_ 13601720 - Trending 🪄👻/` | 18 | 90×120 | 8 |
| 5 | **Gemini Trend** | `Category_ 13601784 - Summer Fun ☀️/` | 10 | 90×120 | 8 |
| 6 | **Holiday Season** | `03_Category_ 13601828 - 🫧 Aesthetic/` | 10 | 90×120 | 8 |

合計 **79 張卡 / 158 個檔案，全部對得上，沒有缺檔。**

### 資料夾裡有、但 Figma 沒列到（所以畫面上看不到）

- `AI Tools/Text to Video`
- `02_Category_ 13601720 - Trending 🪄👻/Pumpkin Carnival`

要上架就把名稱加進 `SECTIONS` 的 `items`。

### 完全沒用到的資料夾

`Category_ 13601833` / `834` / `835` / `836` / `837` / `838`、`assets/images/agent/*.mp4` —
Figma Template 裡沒有對應的 section。要出現就告訴我放在哪一區。

### 單獨使用的檔案

| 檔案 | 用在哪 |
|---|---|
| `icon_ai_mv.png` | 工具格「AI MV」的 icon；也是大格 AI MV 的靜態底圖（contain、淡藍底） |
| `ai_mv.mp4` | 蓋在大格 AI MV 的 icon 上循環播放；播不動時就留 icon |
| `原始素材/` 已不存在 — 附件縮圖改用 `AI Tools/AI Animation.jpg` 等同資料夾圖片 |

---

## 卡片規格（照 Figma）

| 元件 | 尺寸 | 圓角 | 標題 |
|---|---|---|---|
| `HF_item` | 圖 90×120，卡總高隨標題行數（137 / 149 / 161） | 10 | 圖下方 5px，SF Pro Regular 10 / `#96b0b9` |
| `HF_item_varying_width` | 圖 286×161 | 10 | 壓在圖上，底部 24px 漸層條（`#000` α0 → α.3），padding 6，SF Pro Text Semibold 10 / 白 |

## 影片規格（skill §2.6）

`muted` `loop` `playsinline` 在 `src` 之前設定、`preload="none"`、IntersectionObserver(0.5) 排隊，
**同時最多 2 支**、離開畫面暫停、`ended` 補重播（iOS `loop` 不可靠）、
`webkitbeginfullscreen` 防呆、poster 0 / video 1 / 標題 2 分層（否則 iOS 會把播放中的影片蓋到標題上）。

建議：H.264 / MP4、無音軌、< 5 秒、單檔 < 2MB，並附同檔名 `.jpg` poster。

## 圖片銳利度

手機上整個畫面會放大到最大 ~1.375×，再乘 3x DPR ≈ **4.1 device px / layout px**。
90×120 的卡理想是 **369×492**，286×161 的理想是 **1173×660**。
檔名含空白、`&`、`'`、emoji、中文都沒問題（每段路徑都做 `encodeURIComponent`），
但**大小寫要完全一致** — 靜態主機區分大小寫，Mac 不分。
