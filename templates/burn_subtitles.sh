#!/usr/bin/env bash
# يحط ترجمة محروقة على فيديو موجود
# الاستخدام: bash templates/burn_subtitles.sh input.mp4 subs.srt [out.mp4]
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "الاستخدام: bash burn_subtitles.sh <فيديو> <ملف SRT> [الملف الناتج]"
  exit 1
fi

IN="$1"
SRT="$2"
OUT="${3:-out.mp4}"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "❌ ffmpeg مش موجود. شوف خطوة التثبيت في README الرئيسي."
  exit 1
fi
if [ ! -f "$IN" ]; then echo "❌ الفيديو مش موجود: $IN"; exit 1; fi
if [ ! -f "$SRT" ]; then echo "❌ ملف الترجمة مش موجود: $SRT"; exit 1; fi

# مسار مطلق + تهريب عشان ffmpeg
case "$SRT" in
  /*) SRC="$SRT" ;;
  *)  SRC="$(pwd)/$SRT" ;;
esac
ESC=$(printf '%s' "$SRC" | sed "s/\\\\/\\\\\\\\/g; s/:/\\\\:/g; s/'/\\\\'/g; s/,/\\\\,/g")

ffmpeg -y -i "$IN" \
  -vf "subtitles='$ESC':force_style='FontName=Arial,Fontsize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=100'" \
  -c:v libx264 -preset veryfast -crf 20 -c:a copy "$OUT"

echo "✅ تم: $OUT"
