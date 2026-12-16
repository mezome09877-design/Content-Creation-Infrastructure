#!/usr/bin/env python3
"""تفريغ صوت أو فيديو لنص + ملف SRT باستخدام faster-whisper.

أمثلة:
    python templates/transcribe.py --input voice.mp3
    python templates/transcribe.py --input match.mp4 --language ar --model medium
"""
import argparse
import sys
from pathlib import Path


def fmt_time(seconds: float) -> str:
    """تحويل الثواني لصيغة SRT: 00:01:23,456"""
    if seconds < 0:
        seconds = 0
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    ap = argparse.ArgumentParser(description="تفريغ صوت/فيديو لنص وملف SRT")
    ap.add_argument("--input", required=True, help="الملف الصوتي أو الفيديو")
    ap.add_argument("--language", default=None, help="ar للعربي، سيبه فاضي للكشف التلقائي")
    ap.add_argument("--model", default="medium", help="tiny / base / small / medium / large-v3")
    ap.add_argument("--device", default="cpu", choices=["cpu", "cuda"], help="cpu أو cuda")
    ap.add_argument("--output", default=None, help="مسار ملف SRT الناتج")
    args = ap.parse_args()

    src = Path(args.input)
    if not src.exists():
        sys.exit(f"❌ الملف مش موجود: {src}")

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("❌ faster-whisper مش متثبت. شغّل: pip install faster-whisper")

    compute_type = "float16" if args.device == "cuda" else "int8"
    print(f"⏳ بنحمّل موديل {args.model} على {args.device} (أول مرة بينزّل الموديل، ممكن ياخد دقايق)...")
    model = WhisperModel(args.model, device=args.device, compute_type=compute_type)

    segments, info = model.transcribe(
        str(src), language=args.language, vad_filter=True, beam_size=5
    )
    print(f"🌐 اللغة: {info.language} (ثقة {info.language_probability:.0%})")

    srt_path = Path(args.output) if args.output else src.with_suffix(".srt")
    txt_path = srt_path.with_suffix(".txt")

    blocks, texts = [], []
    for i, seg in enumerate(segments, 1):
        text = seg.text.strip()
        if not text:
            continue
        blocks.append(f"{i}\n{fmt_time(seg.start)} --> {fmt_time(seg.end)}\n{text}\n")
        texts.append(text)
        print(f"[{fmt_time(seg.start)}] {text}")

    srt_path.write_text("\n".join(blocks), encoding="utf-8")
    txt_path.write_text("\n".join(texts) + "\n", encoding="utf-8")
    print(f"\n✅ خلص: {srt_path} و {txt_path}")


if __name__ == "__main__":
    main()
