# CraftLink UML

12 月 4 日的相片只作參考，沒有修改。這一套是按 `Group_project_products` 現在的網站重新畫的。

參考相片包括用例、類別、實體關係、活動、循序、狀態同系統結構。新圖沿用這些圖種，內容改成現在網站真正有的功能。

圖檔：

- `png/01_use_case.png`：用例圖
- `png/02_class_account_course.png`：帳戶、管理員、課程、消息
- `png/03_class_shop.png`：購物車、商品、訂單、付款、配送
- `png/04_activity_enroll.png`：預約興趣班
- `png/05_activity_checkout.png`：購物車結帳
- `png/06_sequence_enroll.png`：預約同確認
- `png/07_sequence_pay.png`：結帳同付款
- `png/08_state_enrollment.png`：報名狀態
- `png/09_state_order.png`：訂單狀態
- `png/10_state_payment.png`：付款狀態
- `png/11_er_course.png`：帳戶與課程資料表
- `png/12_er_shop.png`：商品與訂單資料表
- `png/13_architecture.png`：系統結構

簡報：`CraftLink_UML.pptx`

同 12 月 4 日參考圖、以及現在網站的對照：

- 管理員不是另一張表。他是 `CustomUser`，`role = admin`，或者 `is_staff` / `is_superuser`。
- 會員瀏覽消息、管理員發布消息，用虛線表示。消息表沒有會員外鍵。
- 報名用 `student_id` 連會員。訂單用 `buyer_id` 連會員。
- 付款紀錄用 `order_id` 連訂單。
- 訪客購物車存在 session。登入後合併到 `Cart`，結帳先寫入 `Order`，同時建立 `PaymentGateway`。
- 分享作品只展示，不加入購物車。
- 參考圖裡的活動、改期、WhatsApp、Stripe、Celery，現在網站沒有，所以新圖沒有畫進去。
- 付款是轉數快，買家打開恆生網上理財，管理員在後台把付款改為成功。
