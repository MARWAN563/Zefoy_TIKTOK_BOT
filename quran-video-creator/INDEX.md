# 📚 Quran Video Creator - Complete Index
# فهرس شامل - منشئ فيديوهات القرآن الكريم

<div align="center">

**🎯 نقطة الانطلاق الشاملة للمشروع**

**🎯 Complete Starting Point for the Project**

[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-production%20ready-success.svg)](PROJECT_SUMMARY.md)

</div>

---

## 🚀 Quick Links | روابط سريعة

<div dir="rtl">

### للمستخدمين الجدد | For New Users
- 📖 [README الرئيسي](README.md) - ابدأ هنا
- ⚡ [دليل البدء السريع](QUICKSTART.md) - 5 دقائق فقط
- 🔧 [سكريبت التثبيت](install.sh) - Linux/Mac
- 🔧 [سكريبت التثبيت](install.bat) - Windows

### للمطورين | For Developers
- 📁 [هيكل المشروع](PROJECT_STRUCTURE.md) - فهم الكود
- 🤝 [إرشادات المساهمة](CONTRIBUTING.md) - كيفية المساهمة
- 📊 [ملخص المشروع](PROJECT_SUMMARY.md) - نظرة شاملة
- 📝 [سجل التغييرات](CHANGELOG.md) - التحديثات

</div>

---

## 📂 Project Files | ملفات المشروع

### 🔷 Core Application Files | ملفات التطبيق الأساسية

| الملف | السطور | الوصف | Description |
|-------|---------|-------|-------------|
| [config.py](config.py) | 185 | ⚙️ إعدادات المشروع | Project configuration |
| [quran_api.py](quran_api.py) | 338 | 📖 تكامل Quran.com | Quran.com API |
| [video_sources.py](video_sources.py) | 341 | 🎬 مدير الفيديوهات | Video manager |
| [audio_handler.py](audio_handler.py) | 370 | 🎤 معالج الصوت | Audio processor |
| [caption_creator.py](caption_creator.py) | 364 | 📝 منشئ النصوص | Caption creator |
| [video_creator.py](video_creator.py) | 397 | 🎥 منشئ الفيديو | Video assembler |
| [main.py](main.py) | 384 | 🚀 واجهة CLI | CLI interface |

**إجمالي الكود | Total Code:** 2,379 سطر | lines

---

### 📚 Documentation Files | ملفات التوثيق

| الملف | السطور | المحتوى | Content |
|-------|---------|---------|---------|
| [README.md](README.md) | 598 | 📖 التوثيق الرئيسي | Main documentation |
| [QUICKSTART.md](QUICKSTART.md) | 255 | ⚡ البدء السريع | Quick start |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | 432 | 📁 هيكل المشروع | Project structure |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | 314 | 📊 ملخص شامل | Complete summary |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 219 | 🤝 إرشادات المساهمة | Contribution guide |
| [CHANGELOG.md](CHANGELOG.md) | 250+ | 📝 سجل التغييرات | Change log |
| [INDEX.md](INDEX.md) | - | 📚 هذا الملف | This file |

**إجمالي التوثيق | Total Documentation:** 2,000+ سطر | lines

---

### 🔧 Setup & Configuration | التثبيت والإعدادات

| الملف | النوع | الوصف | Description |
|-------|------|-------|-------------|
| [requirements.txt](requirements.txt) | Dependencies | 📦 المتطلبات | Python packages |
| [setup.py](setup.py) | Package | 📦 إعداد الحزمة | Package setup |
| [.env.example](.env.example) | Config | 🔑 قالب البيئة | Environment template |
| [.gitignore](.gitignore) | Git | 🚫 ملفات Git | Git ignore rules |
| [LICENSE](LICENSE) | Legal | ⚖️ الترخيص | MIT License |

---

### 🧪 Testing & Scripts | الاختبار والسكريبتات

| الملف | النوع | المنصة | Platform |
|-------|------|---------|----------|
| [test_basic.py](test_basic.py) | Test | 🧪 اختبار | All platforms |
| [install.sh](install.sh) | Script | 🐧 Linux/Mac | Linux/macOS |
| [install.bat](install.bat) | Script | 🪟 Windows | Windows |

---

### 📁 Data Directories | مجلدات البيانات

| المجلد | الاستخدام | Usage |
|--------|-----------|-------|
| [output/](output/) | 🎬 الفيديوهات المنتجة | Generated videos |
| [cache/](cache/) | 💾 ملفات الكاش | Cached files |
| [temp/](temp/) | ⏳ ملفات مؤقتة | Temporary files |
| [fonts/](fonts/) | 🔤 الخطوط العربية | Arabic fonts |

---

## 🎯 Usage Guides | أدلة الاستخدام

<div dir="rtl">

### 1. للمبتدئين الكامل | Complete Beginners

```
1. اقرأ README.md
2. شغل install.sh أو install.bat
3. أضف Pexels API Key في .env
4. شغل: python main.py check
5. أنشئ أول فيديو: python main.py create -s 1 -v 1
```

### 2. للمستخدمين السريعين | Quick Users

```
1. اقرأ QUICKSTART.md
2. نفذ الأوامر مباشرة
3. ابدأ الإنشاء
```

### 3. للمطورين | Developers

```
1. اقرأ PROJECT_STRUCTURE.md
2. افهم الكود من التعليقات
3. اقرأ CONTRIBUTING.md للمساهمة
4. انظر test_basic.py للأمثلة
```

</div>

---

## 📖 Code Examples | أمثلة الكود

### Example 1: Using QuranAPI

```python
from quran_api import QuranAPI

api = QuranAPI()

# Get all chapters
chapters = api.get_chapters("ar")

# Get specific verse
verses = api.get_verses(2, 255, 255)  # Ayat al-Kursi
verse_text = api.get_verse_text(verses[0])

print(verse_text)
```

### Example 2: Creating Caption

```python
from caption_creator import CaptionCreator

creator = CaptionCreator()

# Create verse caption
caption = creator.create_verse_caption(
    verse_text="بسم الله الرحمن الرحيم",
    verse_number=1,
    surah_name="الفاتحة"
)

# Save caption
creator.save_caption(caption, Path("output/caption.png"))
```

### Example 3: Text to Speech

```python
from audio_handler import AudioHandler

handler = AudioHandler()

# Convert text to speech
audio_path = handler.text_to_speech(
    text="الحمد لله رب العالمين"
)

print(f"Audio saved to: {audio_path}")
```

### Example 4: Complete Video

```python
from video_creator import VideoCreator

creator = VideoCreator()

# Create single verse video
output = creator.create_verse_video(
    verse_text="بسم الله الرحمن الرحيم",
    verse_number=1,
    surah_name="الفاتحة",
    surah_number=1
)

print(f"Video created: {output}")
```

---

## 🔍 Feature Checklist | قائمة المميزات

<div dir="rtl">

### ✅ المميزات المنجزة | Completed Features

- [x] **دعم العربية الكامل** | Full Arabic Support
  - [x] قراءة وكتابة نصوص عربية
  - [x] دعم التشكيل
  - [x] خطوط عربية
  - [x] محاذاة RTL

- [x] **APIs Integration**
  - [x] Quran.com API
  - [x] Pexels API
  - [x] gTTS API

- [x] **Video Processing**
  - [x] تحميل فيديوهات HD
  - [x] تغيير حجم تلقائي
  - [x] دمج فيديو + صوت + نصوص
  - [x] تأثيرات انتقالية

- [x] **Audio Processing**
  - [x] تحويل نص لصوت
  - [x] معالجة صوت متقدمة
  - [x] موسيقى خلفية
  - [x] تأثيرات صوتية

- [x] **CLI Interface**
  - [x] أوامر سهلة
  - [x] ألوان جميلة
  - [x] رسائل ثنائية اللغة
  - [x] مساعدة تفصيلية

- [x] **Documentation**
  - [x] README شامل
  - [x] دليل البدء السريع
  - [x] إرشادات المساهمة
  - [x] توثيق الكود

- [x] **Quality**
  - [x] كود نظيف
  - [x] معالجة أخطاء
  - [x] Caching
  - [x] جودة إنتاج عالية

</div>

---

## 📊 Project Statistics | إحصائيات المشروع

```
📁 Total Files:              20+
📝 Python Code Lines:        2,667
📖 Documentation Lines:      2,000+
💾 Total Lines:              4,485+
📦 Dependencies:             8+
🌐 APIs Used:                2
⭐ Features:                 50+
🔧 CLI Commands:             6
📚 Documentation Files:      7
```

---

## 🛠️ Development Workflow | سير العمل التطويري

```mermaid
graph LR
    A[User Command] --> B[main.py]
    B --> C[VideoCreator]
    C --> D[QuranAPI]
    C --> E[VideoSourceManager]
    C --> F[AudioHandler]
    C --> G[CaptionCreator]
    D --> H[Fetch Verse]
    E --> I[Download Video]
    F --> J[Create Audio]
    G --> K[Create Caption]
    H --> L[Assemble]
    I --> L
    J --> L
    K --> L
    L --> M[Export Video]
```

---

## 🔗 External Resources | مصادر خارجية

<div dir="rtl">

### APIs المستخدمة | APIs Used
- 📖 [Quran.com API](https://quran.api-docs.io/) - مجاني تماماً
- 🎬 [Pexels API](https://www.pexels.com/api/) - مجاني مع التسجيل
- 🎤 [Google gTTS](https://pypi.org/project/gTTS/) - مجاني

### المكتبات | Libraries
- 🎥 [MoviePy](https://zulko.github.io/moviepy/)
- 🖼️ [Pillow](https://pillow.readthedocs.io/)
- 🎵 [PyDub](https://github.com/jiaaro/pydub)
- 💻 [Click](https://click.palletsprojects.com/)

### أدوات إضافية | Additional Tools
- 🎬 [FFmpeg](https://ffmpeg.org/) - مطلوب لـ MoviePy

</div>

---

## 🆘 Getting Help | الحصول على المساعدة

<div dir="rtl">

### للمشاكل التقنية | Technical Issues
1. راجع [README.md](README.md) قسم حل المشاكل
2. شغل `python main.py check` للتشخيص
3. افتح [Issue](https://github.com/yourusername/quran-video-creator/issues) على GitHub

### للأسئلة العامة | General Questions
1. اقرأ [QUICKSTART.md](QUICKSTART.md)
2. راجع الأمثلة في [README.md](README.md)
3. شغل `python main.py examples`

### للمساهمة | Contributing
1. اقرأ [CONTRIBUTING.md](CONTRIBUTING.md)
2. افهم [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
3. ابدأ بالمساهمة!

</div>

---

## 🎓 Learning Path | مسار التعلم

<div dir="rtl">

### المستوى 1: مستخدم أساسي
1. ✅ تثبيت المشروع
2. ✅ إنشاء أول فيديو
3. ✅ استكشاف الأوامر

### المستوى 2: مستخدم متقدم
1. ✅ تخصيص الإعدادات في config.py
2. ✅ استخدام فيديوهات مخصصة
3. ✅ إنشاء سلاسل فيديوهات

### المستوى 3: مطور
1. ✅ فهم هيكل الكود
2. ✅ إضافة ميزات جديدة
3. ✅ المساهمة في المشروع

</div>

---

## 📅 Roadmap | خارطة الطريق

### ✅ Version 1.0.0 (Current)
- [x] Core functionality
- [x] Basic features
- [x] Documentation
- [x] Testing

### 🔄 Version 1.1.0 (Planned)
- [ ] More reciter options
- [ ] Additional effects
- [ ] Template system
- [ ] Performance improvements

### 🚀 Version 2.0.0 (Future)
- [ ] Web interface
- [ ] Desktop GUI
- [ ] Mobile support
- [ ] Cloud processing

---

<div align="center">

## 🌟 Support the Project | دعم المشروع

If you find this project useful, please:

إذا وجدت المشروع مفيداً، يرجى:

⭐ **Star** the repository on GitHub

🐛 **Report** bugs and issues

💡 **Suggest** new features

🤝 **Contribute** code or documentation

📢 **Share** with others

---

**Made with ❤️ for the Holy Quran**

**صُنع بـ ❤️ للقرآن الكريم**

---

### جزاكم الله خيراً | May Allah Reward You

</div>
