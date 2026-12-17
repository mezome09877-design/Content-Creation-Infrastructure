#!/usr/bin/env python3
"""ياخد فيديو + ملف ترجمة ويطلّع شورت عمودي 1080x1920 بترجمة محروقة.

أمثلة:
    python templates/make_shorts.py --input base.mp4 --srt subs.srt --output short.mp4
    python templates/make_shorts.py --input base.mp4 --srt subs.srt --start 00:00:15 --duration 25 --srt-timing source
    python templates/make_shorts.py --input base.mp4 --fit pad
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

W, H = 1080, 1920


SRT_TIMING = re.compile(
    r"(?P<start>[0-9]{2,}:[0-5][0-9]:[0-5][0-9],[0-9]{3})[ \t]*-->[ \t]*"
    r"(?P<end>[0-9]{2,}:[0-5][0-9]:[0-5][0-9],[0-9]{3})(?P<options>[ \t].*)?"
)


def time_ms(value: str) -> int:
    """Parse seconds or HH:MM:SS[.mmm] at SRT precision."""
    if re.fullmatch(r"(?:[0-9]+:[0-5][0-9]:[0-5][0-9]|[0-9]+)(?:\.[0-9]{1,3})?", value) is None:
        raise ValueError(f"وقت غير صالح: {value} (اكتب ثواني أو HH:MM:SS.mmm)")
    parts = value.split(":")
    seconds = Decimal(parts[-1])
    if len(parts) == 3:
        seconds += int(parts[0]) * 3600 + int(parts[1]) * 60
    return int(seconds * 1000)


def srt_time(ms: int) -> str:
    seconds, millis = divmod(ms, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{millis:03}"


def trim_source_srt(text: str, start_ms: int, duration_ms: int | None) -> str:
    cues = []
    for index, block in enumerate(re.split(r"\n[ \t]*\n", text.strip("\n")), 1):
        if not block.strip():
            continue
        lines = block.splitlines()
        if lines[0].strip().isdigit():
            lines = lines[1:]
        timing = SRT_TIMING.fullmatch(lines[0].strip()) if lines else None
        if timing is None or len(lines) < 2:
            raise ValueError(f"صيغة غير صالحة في مقطع الترجمة رقم {index}")
        begin = time_ms(timing["start"].replace(",", ".")) - start_ms
        end = time_ms(timing["end"].replace(",", ".")) - start_ms
        begin = max(0, begin)
        if duration_ms is not None:
            end = min(duration_ms, end)
        if begin >= end:
            continue
        cues.append("\n".join([
            str(len(cues) + 1),
            f'{srt_time(begin)} --> {srt_time(end)}{timing["options"] or ""}',
            *lines[1:],
        ]))
    return "\n\n".join(cues) + "\n" if cues else ""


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
    ap.add_argument("--srt-timing", choices=["source", "clip"], default="source",
                    help="source = توقيت الفيديو الأصلي، clip = توقيت المقطع بعد القص")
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
    with tempfile.TemporaryDirectory(prefix="shorts-srt-") as temp:
        srt = args.srt
        if srt and args.srt_timing == "source" and args.start:
            try:
                start = time_ms(args.start)
                duration = time_ms(args.duration) if args.duration is not None else None
                text = Path(srt).read_text(encoding="utf-8-sig")
                shifted = trim_source_srt(text, start, duration)
            except (ValueError, OSError) as exc:
                ap.error(str(exc))
            if shifted:
                srt = str(Path(temp) / "clip.srt")
                Path(srt).write_text(shifted, encoding="utf-8")
            else:
                print("⚠️ مفيش سطور ترجمة جوه الجزء المحدد.", file=sys.stderr)
                srt = None
        cmd += [
            "-vf", build_filter(srt, args.font_size, args.fit),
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
