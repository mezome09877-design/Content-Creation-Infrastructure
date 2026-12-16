#!/usr/bin/env bash
# تثبيت البنية التحتية بأمر واحد
set -e

echo "== 1/3: التأكد من Python =="
if ! command -v python3 >/dev/null 2>&1; then
  echo "❌ Python مش متثبت. نزّله من https://www.python.org/downloads/ وبعدين شغّل الأمر تاني."
  exit 1
fi
python3 --version

echo "== 2/3: عمل بيئة بايثون =="
python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install --upgrade pip

echo "== 3/3: تثبيت المكتبات الأساسية =="
pip install -r requirements.txt

echo
echo "== التأكد من FFmpeg =="
if command -v ffmpeg >/dev/null 2>&1; then
  ffmpeg -version | head -n 1
  echo "✅ FFmpeg موجود"
else
  echo "⚠️ FFmpeg مش موجود. ثبّته:"
  echo "   لينكس: sudo apt install ffmpeg"
  echo "   ماك:   brew install ffmpeg"
  echo "   ويندوز: https://www.gyan.dev/ffmpeg/builds/"
fi

echo
echo "✅ خلص التثبيت."
echo "كل مرة تشتغل: source .venv/bin/activate"
echo "المكتبات التقيلة (أصوات وموديلات): pip install -r requirements-extra.txt"
