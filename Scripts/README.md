# Scripts — التحميل والتفريغ

الأدوات اللي بتحوّل الفيديو والصوت لمواد أولية تقدر تشتغل عليها.

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| faster-whisper | تفريغ سريع بيدعم العربي | MIT | 2026-11-25 | https://github.com/SYSTRAN/faster-whisper |
| Whisper | التفريغ الأصلي من OpenAI | MIT | 2026-08-31 | https://github.com/openai/whisper |
| whisper.cpp | تفريغ بلغة C++، يشتغل على أي جهاز | MIT | 2026-12-11 | https://github.com/ggml-org/whisper.cpp |
| WhisperX | توقيت لكل كلمة + تمييز المتكلمين | BSD-2-Clause | 2026-11-21 | https://github.com/m-bain/whisperX |
| yt-dlp | تنزيل فيديو/صوت من المنصات | Unlicense | 2026-12-14 | https://github.com/yt-dlp/yt-dlp |

## التثبيت

```bash
pip install faster-whisper yt-dlp whisperx
```

## أمثلة

```bash
# تنزيل الصوت بس
yt-dlp -x --audio-format mp3 "https://youtube.com/shorts/XXXX"

# تفريغ + ترجمة
python ../templates/transcribe.py --input audio.mp3 --language ar
```

**امتى نستخدمه في شغلنا؟** كل شورت بيبدأ هنا: تنزيل اللقطات أو الأغنية، وتفريغ الكلام عشان نعرف نكتب الترجمة.
