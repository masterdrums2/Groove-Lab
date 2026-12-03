#!/usr/bin/env bash
# CraftLink only — always port 8002
set -euo pipefail
cd "$(dirname "$0")"

if [[ ! -d venv ]]; then
  python3 -m venv venv
fi
# shellcheck disable=SC1091
source venv/bin/activate
pip install -q -r requirements.txt
python manage.py migrate
echo "CraftLink → http://127.0.0.1:8002/"
python manage.py runserver 8002
