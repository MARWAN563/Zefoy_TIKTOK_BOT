# 🚀 Quick Start Guide | دليل البدء السريع

<div dir="rtl">

## البدء السريع (5 دقائق)

### 1. التثبيت

```bash
# Windows
install.bat

# Linux/Mac
chmod +x install.sh
./install.sh
```

### 2. إضافة Pexels API Key

1. سجل في [Pexels](https://www.pexels.com/api/) (مجاني)
2. احصل على API Key
3. افتح ملف `.env` وأضف المفتاح:
   ```
   PEXELS_API_KEY=your_key_here
   ```

### 3. فحص التثبيت

```bash
python main.py check
```

### 4. إنشاء أول فيديو

```bash
# فيديو لآية واحدة
python main.py create -s 1 -v 1

# فيديو لسورة كاملة
python main.py create-range -s 112 --start 1 --end 4
```

## أمثلة سريعة

### آيات مشهورة

```bash
# آية الكرسي
python main.py create -s 2 -v 255

# المعوذتين
python main.py create-range -s 113 --start 1 --end 5
python main.py create-range -s 114 --start 1 --end 6

# أول 10 آيات من سورة الكهف
python main.py create-range -s 18 --start 1 --end 10
```

### عرض القوائم

```bash
# عرض السور
python main.py list

# معلومات سورة
python main.py info 1
```

## التخصيص السريع

افتح `config.py` وعدل:

```python
# حجم الخط
CAPTION_SETTINGS["font_size"] = 80

# موضع النص
CAPTION_SETTINGS["text_position"] = "bottom"  # top, center, bottom

# جودة الفيديو
VIDEO_SETTINGS["bitrate"] = "10000k"
```

## حل المشاكل السريع

### MoviePy لا يعمل
```bash
# تثبيت FFmpeg
# Windows: choco install ffmpeg
# Linux: sudo apt install ffmpeg
# Mac: brew install ffmpeg
```

### الخطوط العربية غير واضحة
```bash
# ضع خط عربي (.ttf) في مجلد fonts/
# عدل caption_creator.py لاستخدامه
```

### Pexels API لا يعمل
```bash
# تأكد من ملف .env
# تأكد من صحة API Key
# تأكد من الاتصال بالإنترنت
```

## الحصول على المساعدة

```bash
# عرض المساعدة
python main.py --help
python main.py create --help

# عرض الأمثلة
python main.py examples
```

## الخطوات التالية

- اقرأ [README.md](README.md) للتفاصيل الكاملة
- استكشف ملف `config.py` للتخصيص
- جرب الأمثلة المتقدمة
- شارك إبداعاتك!

---

**صُنع بـ ❤️ للقرآن الكريم**

</div>

---

## Quick Start (5 minutes)

### 1. Install

```bash
# Windows
install.bat

# Linux/Mac
chmod +x install.sh
./install.sh
```

### 2. Add Pexels API Key

1. Sign up at [Pexels](https://www.pexels.com/api/) (free)
2. Get your API Key
3. Open `.env` file and add the key:
   ```
   PEXELS_API_KEY=your_key_here
   ```

### 3. Check Installation

```bash
python main.py check
```

### 4. Create Your First Video

```bash
# Single verse video
python main.py create -s 1 -v 1

# Complete surah video
python main.py create-range -s 112 --start 1 --end 4
```

## Quick Examples

### Famous Verses

```bash
# Ayat al-Kursi
python main.py create -s 2 -v 255

# Al-Mu'awwidhatayn
python main.py create-range -s 113 --start 1 --end 5
python main.py create-range -s 114 --start 1 --end 6

# First 10 verses of Al-Kahf
python main.py create-range -s 18 --start 1 --end 10
```

### View Lists

```bash
# List surahs
python main.py list

# Surah info
python main.py info 1
```

## Quick Customization

Open `config.py` and modify:

```python
# Font size
CAPTION_SETTINGS["font_size"] = 80

# Text position
CAPTION_SETTINGS["text_position"] = "bottom"  # top, center, bottom

# Video quality
VIDEO_SETTINGS["bitrate"] = "10000k"
```

## Quick Troubleshooting

### MoviePy not working
```bash
# Install FFmpeg
# Windows: choco install ffmpeg
# Linux: sudo apt install ffmpeg
# Mac: brew install ffmpeg
```

### Arabic fonts not clear
```bash
# Place Arabic font (.ttf) in fonts/ directory
# Edit caption_creator.py to use it
```

### Pexels API not working
```bash
# Check .env file
# Verify API Key is correct
# Check internet connection
```

## Get Help

```bash
# Show help
python main.py --help
python main.py create --help

# Show examples
python main.py examples
```

## Next Steps

- Read [README.md](README.md) for full details
- Explore `config.py` for customization
- Try advanced examples
- Share your creations!

---

**Made with ❤️ for the Holy Quran**
