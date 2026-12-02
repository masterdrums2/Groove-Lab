# 手作社 CraftLink — 功課 Project

**主題：** 手作達人 × 慈善機構合作興趣班預約系統，附設義賣小店（習作／弱勢社群手作／文創週邊）。

## 放到你 Mac Desktop 的方法

雲端 Agent **無法直接寫入** 你本機 Finder。請把本資料夾下載／複製到：

```text
Desktop / PY4E / Python / 功課Project
```

建議步驟：
1. 從 GitHub 拉呢個 branch，或 Download ZIP
2. 將 `功課Project` 成個資料夾拖去上述路徑
3. 開啟 `uml/png/` 睇圖；報告可直接插入 PNG

## 資料夾結構

```text
功課Project/
├── README.md
└── uml/
    ├── src/          # PlantUML 原始檔（可再改再 render）
    │   ├── 01_use_case.puml
    │   ├── 02_class.puml
    │   ├── 03_sequence_enroll.puml
    │   ├── 04_sequence_order.puml
    │   └── 05_architecture.puml
    └── png/          # 已輸出圖片（交報告用）
        ├── 01_use_case.png
        ├── 02_class.png
        ├── 03_sequence_enroll.png
        ├── 04_sequence_order.png
        └── 05_architecture.png
```

## UML 說明（寫報告可用）

| 圖 | 內容 |
|----|------|
| 用例圖 | 學員／達人／機構／管理員可做咩 |
| 類別圖 | Django Models 同關係（報名 + 訂單 CRUD） |
| 序列圖（報名） | 學員報名興趣班流程 |
| 序列圖（購物） | 義賣下單 + 轉數快待確認 |
| 架構圖 | Django MVT + 建議 apps |

## MVP 範圍（3 人）

- **主：** 興趣班瀏覽、報名、我的報名（CRUD）
- **副：** 商品瀏覽、簡單落單、訂單確認
- **後期：** 完整購物車、自動分帳、文創獨立品牌線
