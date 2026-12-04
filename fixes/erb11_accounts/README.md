# 套用到手作 Erb11_group_project

喺 iTerm 執行（只改手作資料夾，唔影響 food / 音樂）：

```bash
FIX=~/Desktop/PY4E/Python/功課Project/_accounts_fix
PROJ=~/Desktop/PY4E/Python/功課Project/Erb11_group_project

rm -rf "$FIX"
mkdir -p "$FIX"
cd /tmp
curl -L -o fix.zip "https://github.com/masterdrums2/Groove-Lab/archive/refs/heads/cursor/craftlink-ports-f474.zip"
unzip -o fix.zip
cp -R Groove-Lab-cursor-craftlink-ports-f474/fixes/erb11_accounts/files/* "$FIX/"
rm -rf Groove-Lab-cursor-craftlink-ports-f474 fix.zip

cp "$FIX/config/urls.py" "$PROJ/config/urls.py"
cp "$FIX/accounts/urls.py" "$PROJ/accounts/urls.py"
cp "$FIX/accounts/views.py" "$PROJ/accounts/views.py"
mkdir -p "$PROJ/templates/accounts"
cp "$FIX/templates/accounts/"*.html "$PROJ/templates/accounts/"

# 若專案用 truebase，改 extends
for f in "$PROJ/templates/accounts/"*.html; do
  sed -i '' 's/extends "base.html"/extends "truebase.html"/g' "$f"
done

kill -9 $(lsof -t -i :8002) 2>/dev/null
cd "$PROJ"
source venv/bin/activate
python manage.py runserver 8002
```

然後開：
- http://127.0.0.1:8002/accounts/login/
- http://127.0.0.1:8002/accounts/register/
