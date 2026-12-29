# CraftLink UML

根據你交嚟嘅簡報，同埋 `Group_project_products` 實際資料表重新畫：

- `CraftLink_手作社平台介紹-v3.pptx`
- `CraftLink_P3_UML類別圖_加Admin帳.pptx`
- `CraftLink_UML類別圖_User連News版.pptx`
- `erb11 project powerpoint.key`

圖檔：

- `png/01_use_case.png`：用例圖
- `png/02_class_account_course.png`：帳戶、管理員、課程、消息
- `png/03_class_shop.png`：購物車、商品、訂單、付款、配送

簡報：`CraftLink_UML.pptx`

同原稿唔同嘅地方：

- 管理員唔係另一張表。佢係 `CustomUser`，`role = admin`，或者 `is_staff` / `is_superuser`。
- 會員瀏覽消息、管理員發布消息，用虛線表示。消息表冇會員外鍵。
- 報名用 `student_id` 連會員。訂單用 `buyer_id` 連會員。
- 付款紀錄用 `order_id` 連訂單，訂單冇 `gateway_id`。
- 訪客購物車存在 session。登入後合併到 `Cart`，結帳先寫入 `Order`。
