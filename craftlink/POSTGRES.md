# CraftLink 改用 PostgreSQL

## 1. Mac 安裝 Postgres（Homebrew）

```bash
brew install postgresql@16
brew services start postgresql@16

# 確認有 psql
psql --version
```

如果 `psql` 搵唔到：

```bash
echo 'export PATH="$(brew --prefix postgresql@16)/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

## 2. 建立資料庫

```bash
# 用你 Mac 登入名（你係 spy）建立 DB
createdb craftlink

# 或者入 psql 手動建
psql postgres -c "CREATE DATABASE craftlink;"
```

## 3. 手作專案安裝套件 + migrate

```bash
cd ~/Desktop/PY4E/Python/功課Project/handcraft
source venv/bin/activate
pip install "psycopg[binary]>=3.1"

# 確認 settings 已用 postgresql（見下面 settings 改動）
export POSTGRES_DB=craftlink
export POSTGRES_USER=spy
export POSTGRES_PASSWORD=
export POSTGRES_HOST=127.0.0.1
export POSTGRES_PORT=5432

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8002
```

後台：http://127.0.0.1:8002/admin/

## 注意

- SQLite 舊資料（`db.sqlite3`）**唔會**自動搬去 Postgres；要重新加課程／user。
- Food Agent / musicbookingweb 繼續用佢哋自己 DB，唔受影響。
