# 復原手作社 accounts（register / login / dashboard）

GitHub `Erb11_group_project` main **從來未有**呢啲檔（之前只喺本機 untracked，未 push），唔係被 commit 刪咗。

## 本機一次過復原

喺 iTerm：

```bash
PROJ=~/Desktop/PY4E/Python/功課Project/Erb11_group_project
FIX=~/Desktop/PY4E/Python/功課Project/_accounts_fix

rm -rf "$FIX"
mkdir -p "$FIX"
cd /tmp
curl -L -o fix.zip "https://github.com/masterdrums2/Groove-Lab/archive/refs/heads/cursor/restore-erb11-accounts-f474.zip"
unzip -o fix.zip
cp -R Groove-Lab-cursor-restore-erb11-accounts-f474/fixes/erb11_accounts/files/* "$FIX/"
rm -rf Groove-Lab-cursor-restore-erb11-accounts-f474 fix.zip

cp "$FIX/config/urls.py" "$PROJ/config/urls.py"
cp "$FIX/accounts/urls.py" "$PROJ/accounts/urls.py"
cp "$FIX/accounts/views.py" "$PROJ/accounts/views.py"
mkdir -p "$PROJ/templates/accounts"
cp "$FIX/templates/accounts/"*.html "$PROJ/templates/accounts/"

# settings 加 login redirect（若未有）
grep -q 'LOGIN_URL' "$PROJ/config/settings.py" || cat >> "$PROJ/config/settings.py" <<'PY'

LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "accounts:dashboard"
LOGOUT_REDIRECT_URL = "home"
PY

cd "$PROJ"
git add accounts/urls.py accounts/views.py config/urls.py config/settings.py templates/accounts/
git commit -m "Restore accounts register/login/dashboard"
git push origin main
```

之後開：
- http://127.0.0.1:8002/accounts/register/
- http://127.0.0.1:8002/accounts/login/
- http://127.0.0.1:8002/accounts/dashboard/
