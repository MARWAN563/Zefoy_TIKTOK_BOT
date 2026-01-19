# 🎮 Command Reference | مرجع الأوامر

<div align="center">

**دليل شامل لجميع أوامر المشروع**

**Complete Guide to All Project Commands**

</div>

---

## 📋 Table of Contents | جدول المحتويات

- [Installation Commands | أوامر التثبيت](#installation-commands--أوامر-التثبيت)
- [CLI Commands | أوامر التطبيق](#cli-commands--أوامر-التطبيق)
- [Python Usage | استخدام Python](#python-usage--استخدام-python)
- [Development Commands | أوامر التطوير](#development-commands--أوامر-التطوير)

---

## Installation Commands | أوامر التثبيت

### Windows

```bash
# 1. Run installation script
install.bat

# 2. Or manual installation
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 3. Install FFmpeg (using Chocolatey)
choco install ffmpeg

# 4. Configure environment
copy .env.example .env
# Edit .env and add your Pexels API key
```

### Linux/macOS

```bash
# 1. Run installation script
chmod +x install.sh
./install.sh

# 2. Or manual installation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Install FFmpeg
# Ubuntu/Debian:
sudo apt-get install ffmpeg

# macOS:
brew install ffmpeg

# 4. Configure environment
cp .env.example .env
# Edit .env and add your Pexels API key
```

---

## CLI Commands | أوامر التطبيق

### Global Options | خيارات عامة

```bash
# Show version
python main.py --version

# Show help
python main.py --help
```

---

### 1. `list` - List Surahs | عرض السور

```bash
# Show first 20 surahs
python main.py list

# Show all surahs
python main.py list --all

# Help
python main.py list --help
```

**Output Example:**
```
  1. الفاتحة          | Al-Fatihah          (7 آيات | verses)
  2. البقرة          | Al-Baqarah          (286 آيات | verses)
  3. آل عمران        | Ali 'Imran          (200 آيات | verses)
  ...
```

---

### 2. `info` - Surah Information | معلومات السورة

```bash
# Show surah 1 info (Al-Fatihah)
python main.py info 1

# Show surah 2 info (Al-Baqarah)
python main.py info 2

# Show surah 112 info (Al-Ikhlas)
python main.py info 112

# Help
python main.py info --help
```

**Output Example:**
```
الاسم بالعربية | Arabic Name: الفاتحة
الاسم بالإنجليزية | English Name: Al-Fatihah
الرقم | Number: 1
عدد الآيات | Verses Count: 7
مكان النزول | Revelation Place: makkah
```

---

### 3. `create` - Create Single Verse Video | إنشاء فيديو لآية

```bash
# Basic usage - create video for verse 1 of surah 1
python main.py create -s 1 -v 1

# Using full option names
python main.py create --surah 1 --verse 1

# With custom output filename
python main.py create -s 2 -v 255 --output ayat_kursi.mp4

# Help
python main.py create --help
```

**Options:**
- `-s, --surah INTEGER` - Surah number (1-114) **[required]**
- `-v, --verse INTEGER` - Verse number **[required]**
- `-o, --output TEXT` - Output file path (optional)

**Examples:**

```bash
# Al-Fatihah, verse 1
python main.py create -s 1 -v 1

# Ayat al-Kursi (Al-Baqarah, verse 255)
python main.py create -s 2 -v 255

# Al-Ikhlas, verse 1 with custom filename
python main.py create -s 112 -v 1 -o ikhlas_v1.mp4

# Last verse of Al-Baqarah
python main.py create --surah 2 --verse 286 --output baqarah_last.mp4
```

---

### 4. `create-range` - Create Multi-Verse Video | إنشاء فيديو لعدة آيات

```bash
# Basic usage - create video for verses 1-7 of surah 1
python main.py create-range -s 1 --start 1 --end 7

# With custom output
python main.py create-range -s 112 --start 1 --end 4 --output ikhlas.mp4

# Help
python main.py create-range --help
```

**Options:**
- `-s, --surah INTEGER` - Surah number (1-114) **[required]**
- `--start INTEGER` - First verse number **[required]**
- `--end INTEGER` - Last verse number **[required]**
- `-o, --output TEXT` - Output file path (optional)

**Examples:**

```bash
# Complete Al-Fatihah (verses 1-7)
python main.py create-range -s 1 --start 1 --end 7

# Complete Al-Ikhlas (verses 1-4)
python main.py create-range -s 112 --start 1 --end 4

# First 10 verses of Al-Baqarah
python main.py create-range -s 2 --start 1 --end 10

# Complete Al-Falaq with custom filename
python main.py create-range --surah 113 --start 1 --end 5 --output falaq.mp4

# Last 10 verses of Al-Kahf
python main.py create-range -s 18 --start 101 --end 110
```

---

### 5. `check` - Check Installation | فحص التثبيت

```bash
# Check all requirements and configuration
python main.py check
```

**What it checks:**
- ✅ Python libraries (MoviePy, Pillow, etc.)
- ✅ API keys (Pexels)
- ✅ Required directories
- ✅ FFmpeg availability

**Output Example:**
```
🔍 فحص المتطلبات | Checking Requirements

MoviePy              ✅ متوفر
Pillow (PIL)         ✅ متوفر
Requests             ✅ متوفر
gTTS                 ✅ متوفر
Click                ✅ متوفر
Colorama             ✅ متوفر
PyDub                ⚠️  غير متوفر

🔑 API Keys:
Pexels API Key:      ✅ موجود

📁 المجلدات | Directories:
Output               ✅ موجود
Cache                ✅ موجود
Temp                 ✅ موجود
```

---

### 6. `examples` - Show Usage Examples | عرض الأمثلة

```bash
# Show all usage examples
python main.py examples
```

**Output:**
Shows practical examples of all commands with explanations.

---

## Python Usage | استخدام Python

<div dir="rtl">

### استخدام المكتبات مباشرة | Direct Library Usage

</div>

### QuranAPI

```python
from quran_api import QuranAPI

api = QuranAPI()

# Get all chapters
chapters = api.get_chapters("ar")
print(f"Total chapters: {len(chapters)}")

# Get specific chapter
chapter = api.get_chapter_info(1)
print(f"Chapter name: {chapter['name_arabic']}")

# Get verses
verses = api.get_verses(1, 1, 7)
for verse in verses:
    text = api.get_verse_text(verse)
    print(f"Verse {verse['verse_number']}: {text}")

# Get random verse
verse, text = api.get_random_verse()
print(f"Random verse: {text}")
```

### VideoSourceManager

```python
from video_sources import VideoSourceManager

manager = VideoSourceManager()

# Search videos
videos = manager.search_videos("nature", per_page=5)
print(f"Found {len(videos)} videos")

# Get random background video
video_path = manager.get_random_background_video(category="ocean")
print(f"Downloaded to: {video_path}")

# Cleanup temporary videos
manager.cleanup_temp_videos()
```

### AudioHandler

```python
from audio_handler import AudioHandler

handler = AudioHandler()

# Convert text to speech
audio_path = handler.text_to_speech("بسم الله الرحمن الرحيم")
print(f"Audio created: {audio_path}")

# Get audio duration
duration = handler.get_audio_duration(audio_path)
print(f"Duration: {duration} seconds")

# Create verse audio with effects
verse_audio = handler.create_verse_audio(
    verse_text="الحمد لله رب العالمين",
    verse_number=2,
    chapter_number=1,
    add_effects=True
)
```

### CaptionCreator

```python
from caption_creator import CaptionCreator
from pathlib import Path

creator = CaptionCreator()

# Create simple text image
caption = creator.create_text_image("بسم الله الرحمن الرحيم")
print(f"Caption size: {caption.size}")

# Create verse caption
verse_caption = creator.create_verse_caption(
    verse_text="الحمد لله رب العالمين",
    verse_number=2,
    surah_name="الفاتحة",
    include_reference=True
)

# Save caption
output_path = Path("output/my_caption.png")
creator.save_caption(verse_caption, output_path)
```

### VideoCreator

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

# Create multi-verse video
output = creator.create_multiple_verses_video(
    surah_number=1,
    verse_start=1,
    verse_end=7
)
print(f"Multi-verse video: {output}")
```

---

## Development Commands | أوامر التطوير

### Testing | الاختبار

```bash
# Run basic tests
python test_basic.py

# Run with verbose output
VERBOSE=True python test_basic.py

# Run with debug mode
DEBUG=True python test_basic.py
```

### Code Quality | جودة الكود

```bash
# Format code with black (if installed)
black *.py

# Check code style with flake8 (if installed)
flake8 *.py

# Type checking with mypy (if installed)
mypy *.py
```

### Package Management | إدارة الحزمة

```bash
# Install in development mode
pip install -e .

# Build distribution
python setup.py sdist bdist_wheel

# Upload to PyPI (after building)
twine upload dist/*
```

### Git Commands | أوامر Git

```bash
# Initialize repository
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit"

# Add remote
git remote add origin https://github.com/yourusername/quran-video-creator.git

# Push to GitHub
git push -u origin main
```

---

## Environment Variables | متغيرات البيئة

```bash
# In .env file:
PEXELS_API_KEY=your_api_key_here
DEBUG=False
VERBOSE=True
LOG_LEVEL=INFO
```

**How to set:**

```bash
# Windows
set PEXELS_API_KEY=your_key
set DEBUG=True

# Linux/macOS
export PEXELS_API_KEY=your_key
export DEBUG=True
```

---

## Common Workflows | سير عمل شائع

### Workflow 1: Create Single Video

```bash
# 1. Check installation
python main.py check

# 2. View surahs
python main.py list

# 3. Get surah info
python main.py info 1

# 4. Create video
python main.py create -s 1 -v 1

# 5. Check output directory
ls output/
```

### Workflow 2: Create Multiple Videos

```bash
# Create videos for all verses of Al-Fatihah
for i in {1..7}; do
    python main.py create -s 1 -v $i
done

# Or create one video with all verses
python main.py create-range -s 1 --start 1 --end 7
```

### Workflow 3: Batch Processing

```python
# batch_create.py
from video_creator import VideoCreator

creator = VideoCreator()

# List of famous verses
verses = [
    (2, 255),   # Ayat al-Kursi
    (112, 1),   # Al-Ikhlas start
    (113, 1),   # Al-Falaq start
    (114, 1),   # An-Nas start
]

for surah, verse in verses:
    print(f"Creating video for {surah}:{verse}")
    # Get verse text and create video
    # ...
```

---

## Troubleshooting Commands | أوامر حل المشاكل

```bash
# Check Python version
python --version

# Check pip version
pip --version

# Check if FFmpeg is installed
ffmpeg -version

# List installed packages
pip list

# Check specific package
pip show moviepy

# Reinstall all requirements
pip install -r requirements.txt --force-reinstall

# Clear cache
rm -rf cache/*
rm -rf temp/*
rm -rf __pycache__
```

---

<div align="center">

## 💡 Quick Tips | نصائح سريعة

**Always activate virtual environment before running commands**

**دائماً فعّل البيئة الافتراضية قبل تشغيل الأوامر**

```bash
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

---

**Made with ❤️ for the Holy Quran | صُنع بـ ❤️ للقرآن الكريم**

</div>
