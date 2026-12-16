#!/usr/bin/env python3
"""ياخد فيديو + ملف ترجمة ويطلّع شورت عمودي 1080x1920 بترجمة محروقة.

أمثلة:
    python templates/make_shorts.py --input base.mp4 --srt subs.srt --output short.mp4
    python templates/make_shorts.py --input base.mp4 --srt subs.srt --start 00:00:15 --duration 25
    python templates/make_shorts.py --input base.mp4 --fit pad
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

W, H = 1080, 1920


def escape_for_filter(path: str) -> str:
    """تهريب المسار عشان ffmpeg يقبله جوه فلتر subtitles"""
    for ch in ("\\", ":", "'", ",", "[", "]"):
        path = path.replace(ch, "\\" + ch)
    return path


def build_filter(srt: str | None, font_size: str, fit: str) -> str:
    if fit == "pad":
        chain = [
            f"scale={W}:{H}:force_original_aspect_ratio=decrease",
            f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black",
        ]
    else:
        chain = [
            f"scale={W}:{H}:force_original_aspect_ratio=increase",
            f"crop={W}:{H}",
        ]
    chain.append("setsar=1")

    if srt:
        p = escape_for_filter(str(Path(srt).resolve()))
        style = (
            f"FontName=Arial,Fontsize={font_size},PrimaryColour=&H00FFFFFF,"
            "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,"
            "Alignment=2,MarginV=140"
        )
        chain.append(f"subtitles='{p}':force_style='{style}'")

    return ",".join(chain)


def main() -> None:
    ap = argparse.ArgumentParser(description="توليد شورت عمودي بترجمة محروقة")
    ap.add_argument("--input", required=True, help="الفيديو الأصلي")
    ap.add_argument("--srt", default=None, help="ملف الترجمة SRT")
    ap.add_argument("--output", default="short.mp4", help="الملف الناتج")
    ap.add_argument("--start", default=None, help="بداية القص، مثال 00:01:30")
    ap.add_argument("--duration", default=None, help="طول الجزء بالثواني")
    ap.add_argument("--font-size", default="18", help="حجم خط الترجمة")
    ap.add_argument("--fit", default="crop", choices=["crop", "pad"],
                    help="crop = يملأ الشاشة، pad = يظهر الصورة كاملة")
    args = ap.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("❌ ffmpeg مش موجود. شوف خطوة التثبيت في README الرئيسي.")
    if not Path(args.input).exists():
        sys.exit(f"❌ الفيديو مش موجود: {args.input}")
    if args.srt and not Path(args.srt).exists():
        sys.exit(f"❌ ملف الترجمة مش موجود: {args.srt}")

    cmd = ["ffmpeg", "-y"]
    if args.start:
        cmd += ["-ss", args.start]
    cmd += ["-i", args.input]
    if args.duration:
        cmd += ["-t", args.duration]
    cmd += [
        "-vf", build_filter(args.srt, args.font_size, args.fit),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        args.output,
    ]

    print("▶️  " + " ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"✅ تم: {args.output}")


if __name__ == "__main__":
    main()
