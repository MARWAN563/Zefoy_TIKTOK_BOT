# 📖 Quran Video Creator | منشئ فيديوهات القرآن الكريم

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-production%20ready-success)

**مشروع احترافي كامل لإنشاء فيديوهات قرآنية عالية الجودة مع دعم كامل للنصوص العربية**

**Professional complete project for creating high-quality Quran videos with full Arabic text support**

[العربية](#-النسخة-العربية) | [English](#-english-version)

</div>

---

## 🌟 المميزات | Features

<div dir="rtl">

### ✨ المميزات الرئيسية

- ✅ **دعم كامل للنصوص العربية** مع تشكيل صحيح
- ✅ **Captions احترافية** مع تأثيرات بصرية (Stroke, Shadow, Fade)
- ✅ **فيديوهات خلفية HD مجانية** من Pexels API
- ✅ **تحويل نص إلى صوت احترافي** باستخدام Google gTTS
- ✅ **معالجة صوت متقدمة** (موسيقى خلفية، تأثيرات صوتية)
- ✅ **واجهة سطر أوامر سهلة** مع Click
- ✅ **Caching ذكي** للـ APIs والملفات
- ✅ **معالجة أخطاء شاملة** ورسائل واضحة
- ✅ **جودة إنتاج عالية** (1080x1920, 30 FPS, Portrait 9:16)
- ✅ **كود نظيف واحترافي** مع توثيق كامل

</div>

### ✨ Key Features

- ✅ **Full Arabic text support** with proper diacritics
- ✅ **Professional captions** with visual effects (Stroke, Shadow, Fade)
- ✅ **Free HD background videos** from Pexels API
- ✅ **Professional text-to-speech** using Google gTTS
- ✅ **Advanced audio processing** (background music, audio effects)
- ✅ **Easy CLI interface** with Click
- ✅ **Smart caching** for APIs and files
- ✅ **Comprehensive error handling** with clear messages
- ✅ **High production quality** (1080x1920, 30 FPS, Portrait 9:16)
- ✅ **Clean professional code** with full documentation

---

## 📁 هيكل المشروع | Project Structure

```
quran-video-creator/
├── config.py              # إعدادات المشروع | Project configuration
├── quran_api.py          # التكامل مع Quran.com API | Quran.com API integration
├── video_sources.py      # تحميل فيديوهات من Pexels | Download videos from Pexels
├── audio_handler.py      # معالجة الصوت | Audio processing
├── caption_creator.py    # إنشاء النصوص | Caption creation
├── video_creator.py      # تجميع الفيديو | Video assembly
├── main.py              # واجهة التطبيق | Application interface
├── requirements.txt     # المتطلبات | Dependencies
├── README.md           # التوثيق | Documentation
├── .env               # متغيرات البيئة | Environment variables (create this)
├── output/           # الفيديوهات المُنتجة | Generated videos
├── cache/           # ملفات الكاش | Cache files
├── temp/           # ملفات مؤقتة | Temporary files
└── fonts/         # الخطوط العربية | Arabic fonts
```

---

## 🚀 النسخة العربية

### 📋 المتطلبات الأساسية

1. **Python 3.8 أو أحدث**
2. **FFmpeg** (مطلوب لـ MoviePy)
3. **مفتاح API من Pexels** (مجاني)

### 🔧 التثبيت

#### 1. تحميل المشروع

```bash
git clone https://github.com/yourusername/quran-video-creator.git
cd quran-video-creator
```

#### 2. إنشاء بيئة افتراضية (موصى به)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 3. تثبيت المتطلبات

```bash
pip install -r requirements.txt
```

#### 4. تثبيت FFmpeg

**Windows:**
```bash
# باستخدام Chocolatey
choco install ffmpeg

# أو تحميل يدوي من:
# https://www.gyan.dev/ffmpeg/builds/
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

#### 5. الحصول على مفتاح Pexels API

1. اذهب إلى [Pexels API](https://www.pexels.com/api/)
2. سجل حساب مجاني
3. احصل على API Key
4. أنشئ ملف `.env` في المجلد الرئيسي:

```bash
# .env
PEXELS_API_KEY=your_api_key_here
DEBUG=False
VERBOSE=True
```

### 🎯 الاستخدام

#### فحص التثبيت

```bash
python main.py check
```

#### عرض قائمة السور

```bash
# عرض أول 20 سورة
python main.py list

# عرض جميع السور
python main.py list --all
```

#### عرض معلومات سورة

```bash
# سورة الفاتحة
python main.py info 1

# سورة البقرة
python main.py info 2
```

#### إنشاء فيديو لآية واحدة

```bash
# مثال 1: آية من سورة الفاتحة
python main.py create -s 1 -v 1

# مثال 2: آية الكرسي
python main.py create -s 2 -v 255

# مثال 3: مع تحديد اسم الملف
python main.py create -s 112 -v 1 -o ikhlas.mp4

# مثال 4: استخدام الأسماء الكاملة
python main.py create --surah 1 --verse 1 --output bismillah.mp4
```

#### إنشاء فيديو لعدة آيات

```bash
# مثال 1: سورة الفاتحة كاملة
python main.py create-range -s 1 --start 1 --end 7

# مثال 2: سورة الإخلاص
python main.py create-range -s 112 --start 1 --end 4 -o ikhlas.mp4

# مثال 3: أول 5 آيات من سورة البقرة
python main.py create-range --surah 2 --start 1 --end 5
```

#### عرض أمثلة الاستخدام

```bash
python main.py examples
```

#### عرض المساعدة

```bash
# المساعدة العامة
python main.py --help

# مساعدة لأمر معين
python main.py create --help
python main.py create-range --help
```

### ⚙️ التخصيص

يمكنك تخصيص الإعدادات في ملف `config.py`:

#### إعدادات الفيديو

```python
VIDEO_SETTINGS = {
    "resolution": (1080, 1920),  # 9:16 Portrait
    "fps": 30,
    "duration_per_verse": 8,
    "background_opacity": 0.6,
    "bitrate": "8000k",
}
```

#### إعدادات النصوص

```python
CAPTION_SETTINGS = {
    "font_size": 70,
    "font_color": "white",
    "stroke_color": "black",
    "stroke_width": 3,
    "text_position": "center",  # top, center, bottom
    "fade_duration": 0.5,
}
```

#### إعدادات الصوت

```python
AUDIO_SETTINGS = {
    "gtts_lang": "ar",
    "gtts_tld": "com.sa",  # Saudi accent
    "volume": 1.0,
    "background_music_volume": 0.15,
}
```

### 📊 أمثلة متقدمة

#### مثال 1: إنشاء سلسلة فيديوهات

```python
from video_creator import VideoCreator

creator = VideoCreator()

# إنشاء فيديو لكل آية من سورة الفاتحة
for verse_num in range(1, 8):
    verses = creator.quran_api.get_verses(1, verse_num, verse_num)
    if verses:
        verse = verses[0]
        text = creator.quran_api.get_verse_text(verse)
        
        creator.create_verse_video(
            verse_text=text,
            verse_number=verse_num,
            surah_name="الفاتحة",
            surah_number=1
        )
```

#### مثال 2: استخدام فيديو خلفية مخصص

```python
from pathlib import Path

creator.create_verse_video(
    verse_text="بسم الله الرحمن الرحيم",
    verse_number=1,
    surah_name="الفاتحة",
    surah_number=1,
    background_video_path=Path("my_background.mp4")
)
```

### 🐛 حل المشاكل

#### المشكلة: MoviePy لا يعمل

```bash
# تأكد من تثبيت FFmpeg
ffmpeg -version

# أعد تثبيت MoviePy
pip uninstall moviepy
pip install moviepy
```

#### المشكلة: الخطوط العربية لا تظهر بشكل صحيح

```bash
# قم بتحميل خط عربي (مثل Amiri) وضعه في مجلد fonts/
# ثم عدل في caption_creator.py لاستخدام الخط الجديد
```

#### المشكلة: خطأ في Pexels API

```bash
# تأكد من وضع API Key في ملف .env
# تأكد من أن الـ API Key صالح
# تأكد من اتصالك بالإنترنت
```

---

## 🌐 English Version

### 📋 Prerequisites

1. **Python 3.8 or newer**
2. **FFmpeg** (required for MoviePy)
3. **Pexels API Key** (free)

### 🔧 Installation

#### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/quran-video-creator.git
cd quran-video-creator
```

#### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Requirements

```bash
pip install -r requirements.txt
```

#### 4. Install FFmpeg

**Windows:**
```bash
# Using Chocolatey
choco install ffmpeg

# Or download manually from:
# https://www.gyan.dev/ffmpeg/builds/
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

#### 5. Get Pexels API Key

1. Go to [Pexels API](https://www.pexels.com/api/)
2. Create a free account
3. Get your API Key
4. Create `.env` file in the root directory:

```bash
# .env
PEXELS_API_KEY=your_api_key_here
DEBUG=False
VERBOSE=True
```

### 🎯 Usage

#### Check Installation

```bash
python main.py check
```

#### List Surahs

```bash
# Show first 20 surahs
python main.py list

# Show all surahs
python main.py list --all
```

#### Show Surah Information

```bash
# Al-Fatiha
python main.py info 1

# Al-Baqarah
python main.py info 2
```

#### Create Video for Single Verse

```bash
# Example 1: Verse from Al-Fatiha
python main.py create -s 1 -v 1

# Example 2: Ayat al-Kursi
python main.py create -s 2 -v 255

# Example 3: With custom output filename
python main.py create -s 112 -v 1 -o ikhlas.mp4

# Example 4: Using full option names
python main.py create --surah 1 --verse 1 --output bismillah.mp4
```

#### Create Video for Multiple Verses

```bash
# Example 1: Complete Al-Fatiha
python main.py create-range -s 1 --start 1 --end 7

# Example 2: Al-Ikhlas
python main.py create-range -s 112 --start 1 --end 4 -o ikhlas.mp4

# Example 3: First 5 verses of Al-Baqarah
python main.py create-range --surah 2 --start 1 --end 5
```

#### Show Usage Examples

```bash
python main.py examples
```

#### Show Help

```bash
# General help
python main.py --help

# Command-specific help
python main.py create --help
python main.py create-range --help
```

### 📖 API Documentation

#### QuranAPI

```python
from quran_api import QuranAPI

api = QuranAPI()

# Get list of surahs
chapters = api.get_chapters("ar")

# Get specific surah info
chapter = api.get_chapter_info(1)

# Get verses
verses = api.get_verses(1, 1, 7)

# Get random verse
verse, text = api.get_random_verse()
```

#### VideoCreator

```python
from video_creator import VideoCreator

creator = VideoCreator()

# Create single verse video
creator.create_verse_video(
    verse_text="بسم الله الرحمن الرحيم",
    verse_number=1,
    surah_name="الفاتحة",
    surah_number=1
)

# Create multi-verse video
creator.create_multiple_verses_video(
    surah_number=1,
    verse_start=1,
    verse_end=7
)
```

---

## 🤝 المساهمة | Contributing

<div dir="rtl">

نرحب بالمساهمات! إذا كنت ترغب في المساهمة:

1. Fork المشروع
2. أنشئ فرع للميزة الجديدة (`git checkout -b feature/AmazingFeature`)
3. Commit التغييرات (`git commit -m 'Add some AmazingFeature'`)
4. Push إلى الفرع (`git push origin feature/AmazingFeature`)
5. افتح Pull Request

</div>

Contributions are welcome! If you'd like to contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 الترخيص | License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 شكر وتقدير | Acknowledgments

<div dir="rtl">

- **Quran.com API** - لتوفير API مجاني رائع للقرآن الكريم
- **Pexels** - لتوفير فيديوهات HD مجانية
- **Google gTTS** - لخدمة تحويل النص إلى صوت
- **MoviePy** - لمعالجة الفيديو القوية
- **PIL/Pillow** - لمعالجة الصور

</div>

- **Quran.com API** - For providing an excellent free Quran API
- **Pexels** - For providing free HD videos
- **Google gTTS** - For text-to-speech service
- **MoviePy** - For powerful video processing
- **PIL/Pillow** - For image processing

---

## 📧 التواصل | Contact

<div dir="rtl">

للأسئلة والاقتراحات، يرجى فتح Issue على GitHub.

</div>

For questions and suggestions, please open an Issue on GitHub.

---

## 🌟 دعم المشروع | Support the Project

<div dir="rtl">

إذا أعجبك المشروع، لا تنسَ إعطائه ⭐ على GitHub!

</div>

If you like this project, don't forget to give it a ⭐ on GitHub!

---

<div align="center">

**صُنع بـ ❤️ للقرآن الكريم | Made with ❤️ for the Holy Quran**

</div>
