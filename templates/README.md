# القوالب الجاهزة

أربع سكربتات بتاخد ملفاتك وتطلّع نتيجة. كلها بتشتغل بـ Python 3.10+ وFFmpeg.

| القالب | بيعمل إيه |
|---|---|
| `transcribe.py` | يفرّغ صوت أو فيديو لنص + ملف SRT (بـ faster-whisper) |
| `make_shorts.py` | ياخد فيديو + SRT ويطلّع شورت عمودي ١٠٨٠×١٩٢٠ بترجمة محروقة |
| `burn_subtitles.sh` | يحط ترجمة محروقة على فيديو موجود (FFmpeg مباشرة) |
| `combine_audio_video.sh` | يجمع صورة + صوت في فيديو، أو يغيّر صوت فيديو |

---

## ١) transcribe.py — تفريغ

```bash
python templates/transcribe.py --input voice.mp3
python templates/transcribe.py --input match.mp4 --language ar --model medium
```

بيطلع `voice.srt` و`voice.txt` جنب الملف الأصلي.

| الخيار | معناه | الافتراضي |
|---|---|---|
| `--input` | الملف الصوتي أو الفيديو | مطلوب |
| `--language` | لغة الكلام (`ar` للعربي) | كشف تلقائي |
| `--model` | `tiny` / `base` / `small` / `medium` / `large-v3` | `medium` |
| `--device` | `cpu` أو `cuda` | `cpu` |
| `--output` | مسار ملف الـ SRT | نفس اسم الملف |

---

## ٢) make_shorts.py — الشورت النهائي

```bash
python templates/make_shorts.py --input base.mp4 --srt subs.srt --output short.mp4
python templates/make_shorts.py --input base.mp4 --srt subs.srt --start 00:00:15 --duration 25 --srt-timing source
```

بيقص، يكبّر للعمودي ١٠٨٠×١٩٢٠، ويحرق الترجمة في النص تحت.

لو ملف الـ SRT بتوقيت الفيديو الأصلي، استخدم `--srt-timing source` (الافتراضي). لو بتقص من الثانية ١٥، سطر ترجمته بتبدأ عند الثانية ١٧ هيظهر بعد ثانيتين من بداية الشورت. السطور اللي بتعدّي حدود القص بتتقصر عند الحد، والسطور برّه الجزء بتتشال. لو ملف الترجمة جاهز بتوقيت الشورت نفسه من الثانية صفر، استخدم `--srt-timing clip` عشان التوقيت مايتخصمش مرتين.

مع ترجمة بتوقيت الفيديو الأصلي، اكتب وقت بداية القص بالثواني (زي `15.5`) أو `HH:MM:SS.mmm` (زي `00:00:15.500`).

| الخيار | معناه | الافتراضي |
|---|---|---|
| `--input` | الفيديو الأصلي | مطلوب |
| `--srt` | ملف الترجمة UTF-8 | بدون ترجمة |
| `--srt-timing` | `source` لتوقيت الفيديو الأصلي، أو `clip` لتوقيت الشورت | `source` |
| `--output` | الملف الناتج | `short.mp4` |
| `--start` | بداية القص `00:01:30` | من الأول |
| `--duration` | طول الجزء بالثواني | لحد الآخر |
| `--font-size` | حجم خط الترجمة | `18` |

---

## ٣) burn_subtitles.sh — ترجمة محروقة على فيديو

```bash
bash templates/burn_subtitles.sh match.mp4 subs.srt out.mp4
```

بيحرق الترجمة بالخط نفسه على كل الفيديو، من غير ما يغيّر الصوت.

---

## ٤) combine_audio_video.sh — دمج صوت وصورة

```bash
# صورة + أغنية = فيديو
bash templates/combine_audio_video.sh player.png song.mp3 out.mp4

# فيديو موجود + صوت جديد = نفس الفيديو بصوت تاني
bash templates/combine_audio_video.sh clip.mp4 new-voice.mp3 out.mp4
```

السكربت بيفرّق لوحده: لو دخل صورة بيعمل فيديو ثابت بطول الصوت، ولو دخل فيديو بيستبدل الصوت.

---

## مشاكل شائعة

- **`ffmpeg: command not found`** — FFmpeg مش متثبت أو مش في الـ PATH. شوف خطوة ١ في الـ README الرئيسي.
- **الترجمة العربية بتطلع مربعات** — نزّل خط عربي (Cairo أو Noto Naskh Arabic) وثبّته على الجهاز، أو غيّر `FontName` في السكربت لاسم الخط.
- **أول تفريغ بطيء جدًا** — الموديل بيتنزّل مرة واحدة بس (medium ≈ ١.٥ جيجا).
- **الشورت طالع مضغوط من الجناب** — ده طبيعي: الفيديو الأفقي بيتقص لجزء من النص عشان يملا الشاشة العمودية. لو عايز تشوف الصورة كلها، استخدم `--fit pad` في `make_shorts.py`.
