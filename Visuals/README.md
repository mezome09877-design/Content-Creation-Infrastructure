# Visuals — الصور والخلفيات

| الأداة | بتعمل إيه | الترخيص | آخر تحديث | الرابط |
|---|---|---|---|---|
| rembg | إزالة خلفية الصور | MIT | 2026-12-15 | https://github.com/danielgatis/rembg |
| Pillow | قص وكتابة نص على الصور وتحويل الصيغ | MIT-CMU | 2026-12-16 | https://github.com/python-pillow/Pillow |
| ImageMagick | معالجة صور بالسطر أوامر ودفعات | ImageMagick License | 2026-12-16 | https://github.com/ImageMagick/ImageMagick |
| Real-ESRGAN | تكبير الصور والفيديو بجودة عالية | BSD-3-Clause | 2024-08-06 | https://github.com/xinntao/Real-ESRGAN |
| ComfyUI | توليد صور بالذكاء الاصطناعي (اختياري، محتاج كارت شاشة) | GPL-3.0 | 2026-12-16 | https://github.com/Comfy-Org/ComfyUI |

## التثبيت

```bash
pip install "rembg[cpu]" Pillow
sudo apt install imagemagick      # لينكس
```

## أمثلة

```bash
# شيل خلفية صورة لاعب
rembg i player.jpg player.png

# صغّر صورة الغلاف
python -c "from PIL import Image; Image.open('cover.jpg').resize((1080,1920)).save('cover2.jpg')"
```

**امتى نستخدمه في شغلنا؟** صورة اللاعب من غير خلفية، غلاف الشورت، وتكبير صور اللقطات القديمة.

**ملاحظة:** Real-ESRGAN آخر تحديث له أغسطس ٢٠٢٤ — شغال، بس مش بيتحدث. استخدمه بس لو محتاج تكبير فعليًا.
