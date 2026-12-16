#!/usr/bin/env bash
# يجمع صورة + صوت في فيديو، أو يغيّر صوت فيديو موجود
# الاستخدام: bash templates/combine_audio_video.sh <صورة أو فيديو> <صوت> <الناتج>
set -euo pipefail

if [ "$#" -lt 3 ]; then
  echo "الاستخدام: bash combine_audio_video.sh <صورة أو فيديو> <ملف الصوت> <الملف الناتج>"
  exit 1
fi

FIRST="$1"
AUDIO="$2"
OUT="$3"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "❌ ffmpeg مش موجود. شوف خطوة التثبيت في README الرئيسي."
  exit 1
fi
[ -f "$FIRST" ] || { echo "❌ الملف مش موجود: $FIRST"; exit 1; }
[ -f "$AUDIO" ] || { echo "❌ الصوت مش موجود: $AUDIO"; exit 1; }

EXT=$(printf '%s' "${FIRST##*.}" | tr '[:upper:]' '[:lower:]')

case "$EXT" in
  jpg|jpeg|png|webp|bmp|tif|tiff)
    echo "🖼️  صورة + صوت ← فيديو ثابت"
    ffmpeg -y -loop 1 -i "$FIRST" -i "$AUDIO" \
      -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" \
      -c:v libx264 -preset veryfast -crf 20 -tune stillimage -pix_fmt yuv420p \
      -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
    ;;
  *)
    echo "🎬 فيديو + صوت ← استبدال الصوت"
    ffmpeg -y -i "$FIRST" -i "$AUDIO" \
      -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -shortest "$OUT"
    ;;
esac

echo "✅ تم: $OUT"
