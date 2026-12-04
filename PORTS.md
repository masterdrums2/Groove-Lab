# 三個本地專案：獨立目錄 + 獨立 Port

唔好共用同一個資料夾，亦唔好共用同一個 port。

| 專案 | 建議本機目錄 | Port | 網址 |
|------|--------------|------|------|
| **Food Agent** | 你 Food 專案自己個 folder | **8000** | http://127.0.0.1:8000/ |
| **musicbookingweb / Erb11** | `.../Erb11_group_project` 或 musicbookingweb | **8001** | http://127.0.0.1:8001/ |
| **CraftLink 手作社** | `Groove-Lab/craftlink`（本 repo） | **8002** | http://127.0.0.1:8002/ |

## 重要

1. **一個 iTerm Tab = 一個專案**（各自 `cd` 去自己目錄、各自 `source venv`）
2. CraftLink **只**用 `8002`：`python manage.py runserver 8002`
3. 以前嗰個叫 `craftlink` 但入面係 Erb11 嘅資料夾 → **唔好再用**；用本 repo 嘅 `craftlink/`
4. 查 port 有冇人用：
   ```bash
   lsof -i :8000
   lsof -i :8001
   lsof -i :8002
   ```

## CraftLink 啟動

```bash
cd /path/to/Groove-Lab/craftlink
python3 -m venv venv          # 第一次
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # 第一次
python manage.py runserver 8002
```

或：

```bash
./start.sh
```
