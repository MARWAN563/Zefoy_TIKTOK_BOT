"""
إعدادات مشروع إنشاء فيديوهات قرآنية
Configuration settings for Quran Video Creator
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# تحميل متغيرات البيئة / Load environment variables
load_dotenv()

# ========== المسارات الأساسية / Base Paths ==========
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
CACHE_DIR = BASE_DIR / "cache"
FONTS_DIR = BASE_DIR / "fonts"
TEMP_DIR = BASE_DIR / "temp"

# إنشاء المجلدات إذا لم تكن موجودة / Create directories if they don't exist
for directory in [OUTPUT_DIR, CACHE_DIR, FONTS_DIR, TEMP_DIR]:
    directory.mkdir(exist_ok=True)

# ========== إعدادات الفيديو / Video Settings ==========
VIDEO_SETTINGS = {
    "resolution": (1080, 1920),  # Portrait 9:16 for social media
    "fps": 30,
    "duration_per_verse": 8,  # ثواني لكل آية / seconds per verse
    "background_opacity": 0.6,  # شفافية الخلفية / background opacity
    "bitrate": "8000k",
    "codec": "libx264",
    "audio_codec": "aac",
}

# ========== إعدادات النصوص / Text Settings ==========
CAPTION_SETTINGS = {
    # الخطوط العربية / Arabic Fonts (سنستخدم خطوط مدمجة مع النظام)
    "primary_font": "Arial",  # سيتم استبداله بخط عربي إن وُجد
    "font_size": 70,
    "font_color": "white",
    "stroke_color": "black",
    "stroke_width": 3,
    "shadow_offset": (2, 2),
    "shadow_color": "rgba(0,0,0,0.8)",
    
    # موضع النص / Text position
    "text_position": "center",  # top, center, bottom
    "margin_top": 200,
    "margin_bottom": 300,
    "line_spacing": 1.5,
    
    # تأثيرات / Effects
    "fade_duration": 0.5,  # مدة الظهور والاختفاء / fade in/out duration
    "animation": "fade",  # fade, slide, zoom
}

# ========== إعدادات API / API Settings ==========
# Quran.com API (مجاني تماماً / Completely Free)
QURAN_API = {
    "base_url": "https://api.quran.com/api/v4",
    "endpoints": {
        "chapters": "/chapters",
        "verses": "/verses/by_chapter",
        "recitations": "/resources/recitations",
        "translations": "/resources/translations",
    },
    "default_recitation": 7,  # Mishari Rashid al-`Afasy
    "cache_enabled": True,
    "cache_duration": 86400,  # 24 ساعة / hours
}

# Pexels API (مجاني مع مفتاح API / Free with API key)
# احصل على مفتاح من: https://www.pexels.com/api/
PEXELS_API = {
    "api_key": os.getenv("PEXELS_API_KEY", ""),
    "base_url": "https://api.pexels.com/v1",
    "videos_per_page": 10,
    "orientation": "portrait",
    "size": "large",
    
    # كلمات مفتاحية للبحث / Search keywords
    "search_keywords": [
        "nature", "sky", "ocean", "mountains", "clouds",
        "sunset", "stars", "water", "forest", "peaceful",
        "spiritual", "calm", "serene", "beautiful landscape"
    ],
    "cache_enabled": True,
}

# ========== إعدادات الصوت / Audio Settings ==========
AUDIO_SETTINGS = {
    # gTTS Settings
    "gtts_lang": "ar",
    "gtts_slow": False,
    "gtts_tld": "com.sa",  # Saudi accent
    
    # معالجة الصوت / Audio processing
    "volume": 1.0,  # مستوى الصوت الأساسي / main audio volume
    "background_music_volume": 0.15,  # مستوى الموسيقى الخلفية / background music volume
    "normalize": True,
    "fade_in": 0.5,
    "fade_out": 0.5,
    
    # الموسيقى الخلفية / Background music
    "background_music_enabled": True,
    "background_music_sources": [
        # يمكن إضافة روابط لموسيقى مجانية من مصادر مفتوحة
        # Links to free music from open sources can be added
    ],
}

# ========== إعدادات الـ Caching / Caching Settings ==========
CACHE_SETTINGS = {
    "enabled": True,
    "verses_cache": CACHE_DIR / "verses.json",
    "videos_cache": CACHE_DIR / "videos.json",
    "audio_cache": CACHE_DIR / "audio",
    "max_cache_size_mb": 500,
}

# إنشاء مجلد الكاش الصوتي / Create audio cache directory
(CACHE_DIR / "audio").mkdir(exist_ok=True)

# ========== خيارات التصدير / Export Options ==========
EXPORT_SETTINGS = {
    "formats": ["mp4"],  # يمكن إضافة webm, avi, etc
    "filename_format": "{surah_name}_ayah_{ayah_number}_{timestamp}",
    "include_metadata": True,
    "metadata_fields": {
        "title": "قرآن كريم - {surah_name}",
        "artist": "Quran Recitation",
        "comment": "Created with Quran Video Creator",
    },
}

# ========== إعدادات التطوير / Development Settings ==========
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
VERBOSE = os.getenv("VERBOSE", "False").lower() == "true"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# ========== الرسائل / Messages ==========
MESSAGES = {
    "ar": {
        "welcome": "مرحباً بك في مُنشئ فيديوهات القرآن الكريم",
        "processing": "جاري المعالجة...",
        "downloading_video": "جاري تحميل الفيديو الخلفي...",
        "generating_audio": "جاري إنشاء الصوت...",
        "creating_captions": "جاري إنشاء النصوص...",
        "rendering_video": "جاري تصدير الفيديو...",
        "success": "تم إنشاء الفيديو بنجاح!",
        "error": "حدث خطأ أثناء العملية",
    },
    "en": {
        "welcome": "Welcome to Quran Video Creator",
        "processing": "Processing...",
        "downloading_video": "Downloading background video...",
        "generating_audio": "Generating audio...",
        "creating_captions": "Creating captions...",
        "rendering_video": "Rendering video...",
        "success": "Video created successfully!",
        "error": "An error occurred during the process",
    }
}

# اللغة الافتراضية / Default language
DEFAULT_LANGUAGE = "ar"

def get_message(key: str, lang: str = None) -> str:
    """الحصول على رسالة بلغة محددة / Get message in specified language"""
    lang = lang or DEFAULT_LANGUAGE
    return MESSAGES.get(lang, MESSAGES["ar"]).get(key, key)

# ========== معلومات المشروع / Project Info ==========
PROJECT_INFO = {
    "name": "Quran Video Creator",
    "version": "1.0.0",
    "author": "Your Name",
    "description": "Professional Quran video creator with Arabic support",
    "repository": "https://github.com/yourusername/quran-video-creator",
}

if __name__ == "__main__":
    print(f"Configuration loaded for {PROJECT_INFO['name']} v{PROJECT_INFO['version']}")
    print(f"Output directory: {OUTPUT_DIR}")
    print(f"Cache directory: {CACHE_DIR}")
