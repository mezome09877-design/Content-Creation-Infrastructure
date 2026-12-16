# Video_Automation — المونتاج والتجميع

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| FFmpeg | القص والدمج والترجمة المحروقة وتحويل الصيغ | LGPL-2.1+ | 2026-12-16 | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج بالبايثون | MIT | 2026-08-26 | https://github.com/Zulko/moviepy |
| auto-editor | شيل السكتات والوقت الميت | Unlicense | 2026-12-15 | https://github.com/WyattBlue/auto-editor |
| LosslessCut | قص سريع بواجهة رسومية من غير فقدان جودة | GPL-2.0 | 2026-12-16 | https://github.com/mifi/lossless-cut |

## التثبيت

```bash
sudo apt install ffmpeg     # لينكس
brew install ffmpeg         # ماك
pip install moviepy auto-editor
```

## أمثلة

```bash
# قص جزء من فيديو
ffmpeg -ss 00:01:30 -i match.mp4 -t 20 -c copy clip.mp4

# شيل السكتات
auto-editor match.mp4 --output quiet.mp4

# صوّر شورت عمودي بترجمة محروقة
python ../templates/make_shorts.py --input clip.mp4 --srt subs.srt --output short.mp4
```

**امتى نستخدمه في شغلنا؟** في آخر خطوة دايمًا: تجميع الصوت والصورة والترجمة في شورت واحد عمودي ١٠٨٠×١٩٢٠.

**الترخيص:** FFmpeg تحت LGPL-2.1+ في الوضع العادي، وبيبقى GPL لو اتبنى بـ `--enable-gpl`. الاستخدام العادي (أوامر) مجاني بالكامل.
