# Audio — الصوت والتعليق والموسيقى

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| Piper (piper1-gpl) | TTS محلي سريع على CPU، فيه أصوات عربية | GPL-3.0 | 2026-12-15 | https://github.com/OHF-Voice/piper1-gpl |
| Kokoro | TTS بجودة عالية، أساسًا إنجليزي | Apache-2.0 | 2025-08-06 | https://github.com/hexgrad/kokoro |
| coqui-ai-TTS (نسخة المجتمع) | TTS متعدد اللغات، ومنه XTTS اللي بيدعم العربي | MPL-2.0 | 2026-12-16 | https://github.com/idiap/coqui-ai-TTS |
| Demucs | فصل الغنا عن الموسيقى | MIT | 2026-10-26 | https://github.com/adefossez/demucs |
| audio-separator | فصل الأصوات بأمر واحد | MIT | 2026-12-14 | https://github.com/nomadkaraoke/python-audio-separator |
| librosa | تحليل الصوت والإيقاع | ISC | 2026-12-15 | https://github.com/librosa/librosa |
| pydub | قص ودمج الصوت | MIT | 2026-12-09 | https://github.com/jiaaro/pydub |
| pedalboard | مؤثرات صوت احترافية | GPL-3.0 | 2026-11-09 | https://github.com/spotify/pedalboard |

## التثبيت

```bash
pip install piper-tts pydub
pip install -U demucs          # لفصل الغنا
pip install -r ../requirements-extra.txt   # كل التقيل مرة واحدة
```

## أمثلة

```bash
# تحويل نص لصوت (نزّل ملف الصوت .onnx من صفحة Piper الأول)
echo "الكورة ابتدت" | piper --model ar_JO-kareem-medium.onnx --output_file voice.wav

# فصل الغنا عن الموسيقى
demucs song.mp3
```

**امتى نستخدمه في شغلنا؟** لو محتاج تاخد الغنا بس من أغنية (Demucs)، أو تعمل تعليق بصوت آلي (Piper)، أو تظبّط مستوى الصوت قبل الدمج (pydub).

**⚠️** صوت تعليق مصري طبيعي ١٠٠% مش موجود مجانًا. لو الصوت هيكون بصوتك، سجّله بالموبايل — أفضل من أي TTS.
