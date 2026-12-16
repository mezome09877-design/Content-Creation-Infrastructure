# 🎬 البنية التحتية لصناعة المحتوى — Content Creation Infrastructure

**الفايدة في سطر واحد:** كل الأدوات المجانية اللي بتحتاجها عشان تطلّع شورت كورة كل يوم — تفريغ الصوت لنص، ترجمة محروقة، صوت تعليق، إزالة خلفية، وتجميع الفيديو — في مكان واحد، بأوامر جاهزة تنسخها وتشتغل، من غير أي اشتراك مدفوع.

المستودع ده مش برنامج واحد. هو **مكتبة أدوات مفتوحة المصدر + قوالب تشغيل**، متجمّعة ومجرّبة، وكل أداة فيها تفضل ملك أصحابها وترخيصها مكتوب معاها. كل حاجة هنا مجانية 100%، ومفيش أي أداة محتاجة فلوس أو مفتاح API مدفوع.

---

## إيه اللي جوه؟

```
Content-Creation-Infrastructure/
├── Scripts/              أدوات التحميل والتفريغ والتقطيع الذكي
├── Audio/                أصوات التعليق، فصل الغنا عن الموسيقى، معالجة الصوت
├── Visuals/              إزالة الخلفية، الصور، التكبير، توليد الصور
├── Video_Automation/     المونتاج والتجميع والتصدير
├── templates/            سكربتات جاهزة تاخد ملفاتك وتطلّع نتيجة
├── install.sh            تثبيت كل حاجة بأمر واحد
├── requirements.txt      المكتبات الأساسية (خفيفة)
└── requirements-extra.txt المكتبات التقيلة (اختيارية)
```

---

## ابدأ من هنا في ٣ خطوات

**١) نزّل البرنامجين الأساسيين**

- **Python 3.10 أو أحدث** من [python.org/downloads](https://www.python.org/downloads/) — على ويندوز علّم على ✅ **Add Python to PATH** وانت بتثبّت.
- **FFmpeg** (المحرّك اللي بيقص ويدمج الفيديو):
  - ويندوز: من [gyan.dev/ffmpeg/builds](https://www.gyan.dev/ffmpeg/builds/) — نزّل `ffmpeg-release-essentials.zip`، فكّه، وحط مجلد `bin` في الـ PATH.
  - ماك: `brew install ffmpeg`
  - لينكس: `sudo apt install ffmpeg`

**٢) نزّل المستودع**

- الأسهل: اضغط الزرار الأخضر **Code** فوق ← **Download ZIP** ← فك الضغط.
- أو لو عندك git: `git clone https://github.com/mezome09877-design/Content-Creation-Infrastructure.git`

**٣) ثبّت المكتبات**

افتح تيرمنال (أو Command Prompt على ويندوز) جوه مجلد المستودع، واكتب:

```bash
bash install.sh
```

على ويندوز لو `bash` مش موجود، استخدم:

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -U pip
pip install -r requirements.txt
```

كل مرة تشتغل بعد كده، فعّل البيئة الأول:

```bash
# ماك / لينكس
source .venv/bin/activate

# ويندوز
.venv\Scripts\activate
```

---

## الأدوات

> "آخر تحديث" هو تاريخ آخر دفعة كود على المستودع الرسمي، متأكد منه يوم **١٦ ديسمبر ٢٠٢٦**. لو التاريخ قديم قوي، ده معناه إن الأداة بطيئة التحديث أو اتسابت — وده مكتوب في الملاحظات.

### ١) Scripts — التحميل والتفريغ

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| **faster-whisper** | تفريغ الصوت لنص بسرعة عالية، ويدعم العربي كويس. **ده اللي هنستخدمه أساسًا** | MIT | 2026-11-25 | https://github.com/SYSTRAN/faster-whisper |
| **Whisper** (OpenAI) | الأداة الأصلية للتفريغ. أدق شوية في اللغات الصعبة، وأبطأ | MIT | 2026-08-31 | https://github.com/openai/whisper |
| **whisper.cpp** | نفس Whisper بس بلغة C++ — يشتغل على أي جهاز من غير كارت شاشة، وسريع | MIT | 2026-12-11 | https://github.com/ggml-org/whisper.cpp |
| **WhisperX** | تفريغ + توقيت لكل كلمة (مهم للترجمة المحروقة) + تمييز المتكلمين | BSD-2-Clause | 2026-11-21 | https://github.com/m-bain/whisperX |
| **yt-dlp** | تنزيل فيديو أو صوت من يوتيوب وأغلب المنصات. **أقوى أداة في المجال** | Unlicense | 2026-12-14 | https://github.com/yt-dlp/yt-dlp |

**أوامر سريعة:**

```bash
pip install faster-whisper yt-dlp whisperx

# تنزيل صوت بس من لينك
yt-dlp -x --audio-format mp3 "https://youtube.com/shorts/XXXX"

# تفريغ ملف صوتي (أول مرة هينزّل الموديل، ممكن ياخد دقايق)
python templates/transcribe.py --input audio.mp3 --output subs.srt --language ar
```

---

### ٢) Audio — الصوت والتعليق

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| **Piper** (النسخة الجديدة) | صوت تعليق محلي سريع جدًا، يشتغل على CPU، فيه أصوات عربية | GPL-3.0 | 2026-12-15 | https://github.com/OHF-Voice/piper1-gpl |
| **Kokoro** | صوت تعليق بجودة عالية جدًا وحجم صغير — بس أساسًا إنجليزي | Apache-2.0 | 2025-08-06 | https://github.com/hexgrad/kokoro |
| **coqui-ai-TTS** (نسخة المجتمع) | TTS متعدد اللغات، ومنه **XTTS** اللي بيدعم العربي | MPL-2.0 | 2026-12-16 | https://github.com/idiap/coqui-ai-TTS |
| **Demucs** | فصل الغنا عن الموسيقى (stems) — تفصل الغنا والدرامز والبيس | MIT | 2026-10-26 | https://github.com/adefossez/demucs |
| **audio-separator** | واجهة سهلة لفصل الأصوات بموديلات مختلفة، أمر واحد | MIT | 2026-12-14 | https://github.com/nomadkaraoke/python-audio-separator |
| **librosa** | تحليل الصوت: الإيقاع، النغمة، الطاقة — لو عايز تقطع على الإيقاع | ISC | 2026-12-15 | https://github.com/librosa/librosa |
| **pydub** | قص ودمج وتغيير حجم الصوت بأوامر بسيطة | MIT | 2026-12-09 | https://github.com/jiaaro/pydub |
| **pedalboard** (Spotify) | مؤثرات صوت احترافية (reverb، ضغط، EQ) بجودة استوديو | GPL-3.0 | 2026-11-09 | https://github.com/spotify/pedalboard |

**أوامر سريعة:**

```bash
pip install piper-tts pydub

# تحويل نص لصوت عربي (نزّل ملف الصوت من صفحة Piper الأول)
echo "الكورة ابتدت" | piper --model ar_JO-kareem-medium.onnx --output_file voice.wav

# فصل الغنا عن الموسيقى
pip install -U demucs
demucs song.mp3          # بيطلع مجلد separated/ فيه vocals.wav و no_vocals.wav
```

**⚠️ الحقيقة عن الأصوات العربية:** مفيش أداة مجانية مفتوحة المصدر بتطلّع صوت **مصري** طبيعي ١٠٠%. الأقرب: Piper بأصواته العربية، وXTTS من نسخة coqui. لو التعليق بصوتك انت، سجّله بموبايلك — الجودة هتكون أحسن من أي TTS مجاني، والتفريغ والترجمة هما اللي بنعملهم بالأدوات دي.

---

### ٣) Visuals — الصور والخلفيات

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| **rembg** | إزالة خلفية الصور بأمر واحد — مثالي لصور اللاعيبة | MIT | 2026-12-15 | https://github.com/danielgatis/rembg |
| **Pillow** | قص، تصغير، كتابة نص على الصور، تحويل الصيغ | MIT-CMU | 2026-12-16 | https://github.com/python-pillow/Pillow |
| **ImageMagick** | معالجة صور بالسطر أوامر: دمج، ظل، إطارات، دفعات كاملة | ImageMagick License | 2026-12-16 | https://github.com/ImageMagick/ImageMagick |
| **Real-ESRGAN** | تكبير الصور والفيديو القديم بجودة عالية (upcaling بالذكاء الاصطناعي) | BSD-3-Clause | 2024-08-06 | https://github.com/xinntao/Real-ESRGAN |
| **ComfyUI** | توليد صور بالذكاء الاصطناعي بواجهة سهلة — اختياري ومحتاج كارت شاشة | GPL-3.0 | 2026-12-16 | https://github.com/Comfy-Org/ComfyUI |

**أوامر سريعة:**

```bash
pip install "rembg[cpu]" Pillow

# إزالة خلفية صورة
rembg i player.jpg player-nobg.png
```

**ملاحظة:** Real-ESRGAN آخر تحديث ليه أغسطس ٢٠٢٤ — لسه شغال ومش مؤرشف، بس مش بيتحدث. لو مش محتاج تكبير، سيبك منه.

---

### ٤) Video_Automation — المونتاج

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| **FFmpeg** | المحرّك الأساسي: قص، دمج، ترجمة محروقة، تحويل صيغ، تسريع. **أهم أداة في المستودع** | LGPL-2.1+ | 2026-12-16 | https://github.com/FFmpeg/FFmpeg |
| **MoviePy** | مونتاج بالبايثون: تقطيع، عناوين، مؤثرات، تركيب فيديو فوق فيديو | MIT | 2026-08-26 | https://github.com/Zulko/moviepy |
| **auto-editor** | بيقص السكتات والوقت الميت من الفيديو تلقائيًا | Unlicense | 2026-12-15 | https://github.com/WyattBlue/auto-editor |
| **LosslessCut** | برنامج بواجهة رسومية للقص السريع من غير إعادة ترميز (مش بيوفر جودة) | GPL-2.0 | 2026-12-16 | https://github.com/mifi/lossless-cut |

**أوامر سريعة:**

```bash
pip install moviepy auto-editor

# قص جزء من فيديو من الدقيقة ١:٣٠ لمدة ٢٠ ثانية
ffmpeg -ss 00:01:30 -i match.mp4 -t 20 -c copy clip.mp4

# شيل السكتات والوقت الميت
auto-editor match.mp4 --output quiet.mp4
```

---

## قوالب جاهزة (`templates/`)

كل قالب بياخد ملفاتك وبيطلّع نتيجة، من غير ما تكتب كود.

| القالب | بيعمل إيه | الأمر |
|---|---|---|
| `make_shorts.py` | ياخد فيديو + ترجمة، ويطلّع Short عمودي ١٠٨٠×١٩٢٠ بترجمة محروقة | `python templates/make_shorts.py --input match.mp4 --srt subs.srt --output short.mp4` |
| `transcribe.py` | يفرّغ أي صوت أو فيديو لنص + ملف ترجمة SRT | `python templates/transcribe.py --input voice.mp3 --language ar` |
| `burn_subtitles.sh` | يحط ترجمة محروقة على فيديو موجود | `bash templates/burn_subtitles.sh match.mp4 subs.srt out.mp4` |
| `combine_audio_video.sh` | يجمع صورة + صوت في فيديو، أو يغيّر صوت فيديو | `bash templates/combine_audio_video.sh cover.jpg song.mp3 out.mp4` |

التفاصيل الكاملة لكل قالب في [`templates/README.md`](templates/README.md).

---

## إزاي نستخدم ده في شغل القناة (روتين شورت واحد)

1. **هات الماتش أو اللقطات:** `yt-dlp -x --audio-format mp3 "اللينك"` للصوت، أو نزّل الفيديو نفسه.
2. **افصل الغنا عن الموسيقى** لو محتاج: `demucs song.mp3` ← تاخد `vocals.wav`.
3. **فرّغ الصوت لنص بترجمة:** `python templates/transcribe.py --input vocals.wav --language ar`
4. **ظبّط النص** (الترجمة اللي هتتكتب على الشاشة) في ملف الـ SRT.
5. **حضّر صورة الغلاف:** شيل خلفية صورة اللاعب بـ `rembg i player.jpg player.png`.
6. **جمّع:** `bash templates/combine_audio_video.sh player.png song.mp3 base.mp4`
7. **اطلع الشورت النهائي:** `python templates/make_shorts.py --input base.mp4 --srt subs.srt --output short.mp4`

النتيجة: شورت عمودي، صوت الأغنية، وترجمة محروقة — كله بأدوات مجانية ومن غير نت في معظم الخطوات.

---

## حاجات لازم تعرفها قبل ما تبدأ

- **أول تشغيل بياخد وقت.** الموديلات بتتنزّل مرة واحدة (faster-whisper medium ≈ ١.٥ جيجا، large ≈ ٣ جيجا). بعد كده بيشتغل أوفلاين.
- **السرعة على CPU.** التفريغ بـ `medium` على لابتوب عادي: تقريبًا ٢–٥ دقايق لكل ١٠ دقايق صوت. لو عندك كارت شاشة NVIDIA، استخدم `--device cuda` وهيتم أسرع ١٠ مرات.
- **الترجمة العربية على الشاشة.** لازم خط بيدعم العربي (زي Cairo أو Noto Naskh Arabic) متثبت على الجهاز، عشان FFmpeg يكتب الحروف صح.
- **التراخيص.** معظم الأدوات MIT أو Apache — استخدمها تجاريًا براحتك. لكن Piper وpedalboard وComfyUI وLosslessCut ترخيصهم GPL: لو هتوزّع منتج مبني عليهم، لازم تلتزم بشروط GPL. الأدوات نفسها مجانية في كل الأحوال.
- **مفيش أي مفاتيح أو إيميلات في المستودع ده.** ولو أضفت مفتاح لأي أداة بعدين، حطه في ملف `.env` — وهو متجاهل في `.gitignore` أصلًا.

---

## أدوات اتجنبناها (ميتة أو مهجورة)

دي أدوات مشهورة بس اتسابت، وحطيناها هنا عشان لو شفتها في شرح قديم على يوتيوب متضيّعش وقتك فيها:

| الأداة القديمة | حالتها | البديل الشغال |
|---|---|---|
| `rhasspy/piper` | مؤرشف من أغسطس ٢٠٢٥ | `OHF-Voice/piper1-gpl` |
| `facebookresearch/demucs` | مؤرشف من أبريل ٢٠٢٤ | `adefossez/demucs` |
| `coqui-ai/TTS` | آخر تحديث أغسطس ٢٠٢٤ (الشركة قفلت) | `idiap/coqui-ai-TTS` |
| `mozilla/TTS` | آخر تحديث نوفمبر ٢٠٢٣ | `idiap/coqui-ai-TTS` |
| `jianfch/stable-ts` | مؤرشف من مايو ٢٠٢٦ | `faster-whisper` أو `WhisperX` |
| `kkroening/ffmpeg-python` | آخر تحديث أغسطس ٢٠٢٤، بطيء | FFmpeg مباشرة أو `MoviePy` |
| `Purfview/whisper-standalone-win` | مفيش ترخيص مفتوح واضح | `whisper.cpp` |

---

## الترخيص

الكود والقوالب اللي في المستودع ده تحت ترخيص **MIT** (شوف ملف `LICENSE`) — يعني استخدمهم وعدّلهم وانشرهم براحتك. كل أداة خارجية بتحتفظ بترخيصها المكتوب في الجدول.
