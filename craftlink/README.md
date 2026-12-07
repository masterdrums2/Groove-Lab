# CraftLink 手作社

社區手作興趣班預約 + 義賣小店（Django + **PostgreSQL**）。

**固定開發網址：http://127.0.0.1:8002/**  
（Food Agent 8000；musicbookingweb 8001 — 見 `PORTS.md`）

資料庫設定見 `POSTGRES.md`。

## 快速開始

```bash
# 先起好 Postgres，並 createdb craftlink
cd craftlink
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export POSTGRES_DB=craftlink
export POSTGRES_USER=$USER
export POSTGRES_HOST=127.0.0.1
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8002
```
