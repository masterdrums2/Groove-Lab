# CraftLink 手作社

社區手作興趣班預約 + 義賣小店（Django）。

**固定開發網址：http://127.0.0.1:8002/**  
（Food Agent 用 8000；musicbookingweb 用 8001 — 見 repo 根目錄 `PORTS.md`）

## 快速開始

```bash
cd craftlink
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8002
```

或 `./start.sh`
