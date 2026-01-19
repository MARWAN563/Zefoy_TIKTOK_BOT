# 📂 Project Structure | هيكل المشروع

<div dir="rtl">

## نظرة عامة على المشروع

هذا مشروع احترافي كامل لإنشاء فيديوهات قرآنية عالية الجودة. تم تصميمه بطريقة modular وقابل للتوسع.

## هيكل الملفات

</div>

```
quran-video-creator/
│
├── 📄 Core Application Files (ملفات التطبيق الأساسية)
│   ├── config.py                # ⚙️  Project configuration
│   ├── quran_api.py            # 📖 Quran.com API integration
│   ├── video_sources.py        # 🎬 Pexels video downloader
│   ├── audio_handler.py        # 🎤 Text-to-speech & audio processing
│   ├── caption_creator.py      # 📝 Caption/subtitle creation
│   ├── video_creator.py        # 🎥 Main video assembly
│   └── main.py                 # 🚀 CLI interface
│
├── 📦 Package Files (ملفات الحزمة)
│   ├── setup.py                # Package setup script
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example           # Environment variables template
│   └── .gitignore             # Git ignore rules
│
├── 📚 Documentation (التوثيق)
│   ├── README.md              # Main documentation (EN/AR)
│   ├── QUICKSTART.md          # Quick start guide
│   ├── CONTRIBUTING.md        # Contribution guidelines
│   ├── PROJECT_STRUCTURE.md   # This file
│   └── LICENSE                # MIT License
│
├── 🔧 Installation Scripts (سكريبتات التثبيت)
│   ├── install.sh             # Linux/macOS installer
│   └── install.bat            # Windows installer
│
├── 🧪 Testing (الاختبار)
│   └── test_basic.py          # Basic functionality tests
│
└── 📁 Data Directories (مجلدات البيانات)
    ├── output/                # Generated videos
    ├── cache/                 # API & file cache
    ├── temp/                  # Temporary files
    └── fonts/                 # Arabic fonts
```

---

## 📄 File Descriptions | وصف الملفات

### Core Files

#### `config.py`
<div dir="rtl">

**الوصف:** ملف الإعدادات المركزي للمشروع

**المحتويات:**
- إعدادات الفيديو (دقة، FPS، bitrate)
- إعدادات النصوص (خطوط، ألوان، تأثيرات)
- إعدادات الصوت (gTTS، موسيقى خلفية)
- إعدادات APIs (Quran.com, Pexels)
- إعدادات الكاش والتصدير

**متى تعدله:** عند تخصيص جودة الفيديو أو مظهر النصوص

</div>

**Description:** Central configuration file

**Contents:**
- Video settings (resolution, FPS, bitrate)
- Caption settings (fonts, colors, effects)
- Audio settings (gTTS, background music)
- API settings (Quran.com, Pexels)
- Cache and export settings

**When to modify:** When customizing video quality or caption appearance

---

#### `quran_api.py`
<div dir="rtl">

**الوصف:** التكامل مع Quran.com API

**الوظائف الرئيسية:**
- `get_chapters()` - الحصول على قائمة السور
- `get_chapter_info()` - معلومات سورة محددة
- `get_verses()` - الحصول على الآيات
- `get_verse_text()` - استخراج نص الآية
- `get_random_verse()` - آية عشوائية

**المميزات:**
- ✅ Caching ذكي
- ✅ معالجة أخطاء شاملة
- ✅ دعم اللغات المتعددة

</div>

**Description:** Quran.com API integration

**Main Functions:**
- `get_chapters()` - Get list of surahs
- `get_chapter_info()` - Specific surah information
- `get_verses()` - Get verses
- `get_verse_text()` - Extract verse text
- `get_random_verse()` - Random verse

**Features:**
- ✅ Smart caching
- ✅ Comprehensive error handling
- ✅ Multi-language support

---

#### `video_sources.py`
<div dir="rtl">

**الوصف:** إدارة تحميل فيديوهات الخلفية من Pexels

**الوظائف الرئيسية:**
- `search_videos()` - البحث عن فيديوهات
- `get_popular_videos()` - فيديوهات شائعة
- `download_video()` - تحميل فيديو
- `get_random_background_video()` - فيديو خلفية عشوائي

**المميزات:**
- ✅ دعم Pexels API
- ✅ تحميل تلقائي
- ✅ اختيار ذكي للجودة

</div>

**Description:** Background video download manager from Pexels

**Main Functions:**
- `search_videos()` - Search for videos
- `get_popular_videos()` - Popular videos
- `download_video()` - Download video
- `get_random_background_video()` - Random background video

**Features:**
- ✅ Pexels API support
- ✅ Automatic download
- ✅ Smart quality selection

---

#### `audio_handler.py`
<div dir="rtl">

**الوصف:** معالجة الصوت وتحويل النص إلى كلام

**الوظائف الرئيسية:**
- `text_to_speech()` - تحويل نص إلى صوت
- `get_audio_duration()` - الحصول على مدة الصوت
- `adjust_audio_speed()` - ضبط سرعة الصوت
- `add_background_music()` - إضافة موسيقى خلفية
- `add_fade_effects()` - تأثيرات الظهور والاختفاء

**المميزات:**
- ✅ gTTS للنص العربي
- ✅ PyDub للمعالجة المتقدمة
- ✅ Caching للصوت

</div>

**Description:** Audio processing and text-to-speech

**Main Functions:**
- `text_to_speech()` - Convert text to speech
- `get_audio_duration()` - Get audio duration
- `adjust_audio_speed()` - Adjust audio speed
- `add_background_music()` - Add background music
- `add_fade_effects()` - Fade in/out effects

**Features:**
- ✅ gTTS for Arabic text
- ✅ PyDub for advanced processing
- ✅ Audio caching

---

#### `caption_creator.py`
<div dir="rtl">

**الوصف:** إنشاء نصوص احترافية للفيديو

**الوظائف الرئيسية:**
- `create_text_image()` - إنشاء صورة نصية
- `create_verse_caption()` - caption لآية قرآنية
- `create_animated_caption_frames()` - إطارات متحركة

**المميزات:**
- ✅ دعم كامل للعربية
- ✅ Stroke & Shadow
- ✅ تأثيرات Fade
- ✅ تقسيم نص ذكي

</div>

**Description:** Professional caption creation for videos

**Main Functions:**
- `create_text_image()` - Create text image
- `create_verse_caption()` - Quran verse caption
- `create_animated_caption_frames()` - Animated frames

**Features:**
- ✅ Full Arabic support
- ✅ Stroke & Shadow
- ✅ Fade effects
- ✅ Smart text wrapping

---

#### `video_creator.py`
<div dir="rtl">

**الوصف:** تجميع الفيديو النهائي

**الوظائف الرئيسية:**
- `create_verse_video()` - فيديو لآية واحدة
- `create_multiple_verses_video()` - فيديو لعدة آيات

**المميزات:**
- ✅ MoviePy للمعالجة
- ✅ تغيير حجم تلقائي
- ✅ دمج فيديو + صوت + نصوص
- ✅ تأثيرات انتقالية

</div>

**Description:** Final video assembly

**Main Functions:**
- `create_verse_video()` - Single verse video
- `create_multiple_verses_video()` - Multi-verse video

**Features:**
- ✅ MoviePy processing
- ✅ Automatic resizing
- ✅ Video + audio + caption merge
- ✅ Transition effects

---

#### `main.py`
<div dir="rtl">

**الوصف:** واجهة سطر الأوامر الرئيسية

**الأوامر:**
- `list` - عرض قائمة السور
- `info` - معلومات سورة
- `create` - إنشاء فيديو لآية
- `create-range` - فيديو لعدة آيات
- `check` - فحص التثبيت
- `examples` - عرض الأمثلة

**المميزات:**
- ✅ واجهة Click
- ✅ Colorama للألوان
- ✅ رسائل ثنائية اللغة

</div>

**Description:** Main CLI interface

**Commands:**
- `list` - List surahs
- `info` - Surah information
- `create` - Create single verse video
- `create-range` - Multi-verse video
- `check` - Check installation
- `examples` - Show examples

**Features:**
- ✅ Click interface
- ✅ Colorama colors
- ✅ Bilingual messages

---

## 🔄 Workflow | سير العمل

<div dir="rtl">

### عملية إنشاء فيديو:

1. **المستخدم يشغل الأمر:**
   ```bash
   python main.py create -s 1 -v 1
   ```

2. **main.py يستقبل الأمر:**
   - يتحقق من المدخلات
   - ينشئ كائن VideoCreator

3. **VideoCreator يبدأ العمل:**
   - يستخدم QuranAPI لجلب الآية
   - يستخدم VideoSourceManager لتحميل فيديو خلفية
   - يستخدم AudioHandler لإنشاء الصوت
   - يستخدم CaptionCreator لإنشاء النصوص

4. **التجميع النهائي:**
   - MoviePy يدمج جميع المكونات
   - الفيديو يُصدر إلى مجلد output/

</div>

### Video Creation Process:

1. **User runs command:**
   ```bash
   python main.py create -s 1 -v 1
   ```

2. **main.py receives command:**
   - Validates inputs
   - Creates VideoCreator object

3. **VideoCreator starts work:**
   - Uses QuranAPI to fetch verse
   - Uses VideoSourceManager to download background
   - Uses AudioHandler to create audio
   - Uses CaptionCreator to create captions

4. **Final assembly:**
   - MoviePy merges all components
   - Video exported to output/

---

## 🔧 Customization Guide | دليل التخصيص

<div dir="rtl">

### تخصيص جودة الفيديو:

في `config.py`:
```python
VIDEO_SETTINGS = {
    "resolution": (1080, 1920),  # غيرها لدقة مختلفة
    "fps": 30,                   # معدل الإطارات
    "bitrate": "8000k",         # جودة أعلى = bitrate أعلى
}
```

### تخصيص النصوص:

```python
CAPTION_SETTINGS = {
    "font_size": 70,            # حجم الخط
    "font_color": "white",      # لون الخط
    "text_position": "center",  # موضع النص
}
```

### إضافة خط عربي مخصص:

1. ضع ملف `.ttf` في مجلد `fonts/`
2. عدل في `caption_creator.py`:
   ```python
   arabic_fonts = [
       "fonts/your_font.ttf",  # أضف هذا السطر
       # ... بقية الخطوط
   ]
   ```

</div>

### Customize Video Quality:

In `config.py`:
```python
VIDEO_SETTINGS = {
    "resolution": (1080, 1920),  # Change for different resolution
    "fps": 30,                   # Frame rate
    "bitrate": "8000k",         # Higher quality = higher bitrate
}
```

### Customize Captions:

```python
CAPTION_SETTINGS = {
    "font_size": 70,            # Font size
    "font_color": "white",      # Font color
    "text_position": "center",  # Text position
}
```

### Add Custom Arabic Font:

1. Place `.ttf` file in `fonts/` directory
2. Edit in `caption_creator.py`:
   ```python
   arabic_fonts = [
       "fonts/your_font.ttf",  # Add this line
       # ... rest of fonts
   ]
   ```

---

## 📊 Dependencies | الاعتماديات

```
moviepy       → Video processing
Pillow (PIL)  → Image processing
requests      → HTTP requests
gTTS          → Text-to-speech
pydub         → Audio processing (optional)
click         → CLI interface
colorama      → Terminal colors
python-dotenv → Environment variables
```

---

<div align="center">

**Made with ❤️ for the Holy Quran | صُنع بـ ❤️ للقرآن الكريم**

</div>
