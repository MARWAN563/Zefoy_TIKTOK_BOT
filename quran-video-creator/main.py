#!/usr/bin/env python3
"""
Quran Video Creator - Main Application
منشئ فيديوهات القرآن الكريم - التطبيق الرئيسي

Professional Quran video creator with Arabic support
"""

import click
from pathlib import Path
from typing import Optional
import sys
from colorama import init, Fore, Style

# تهيئة colorama / Initialize colorama
init(autoreset=True)

import config
from quran_api import QuranAPI
from video_creator import VideoCreator, MOVIEPY_AVAILABLE

class QuranVideoApp:
    """
    التطبيق الرئيسي / Main application
    """
    
    def __init__(self):
        self.quran_api = QuranAPI()
        self.video_creator = None
        
        if MOVIEPY_AVAILABLE:
            self.video_creator = VideoCreator()
    
    def display_banner(self):
        """عرض شعار التطبيق / Display application banner"""
        banner = f"""
{Fore.CYAN}{'='*60}
{Fore.GREEN}    📖 منشئ فيديوهات القرآن الكريم | Quran Video Creator
{Fore.CYAN}{'='*60}
{Fore.YELLOW}    الإصدار | Version: {config.PROJECT_INFO['version']}
{Fore.MAGENTA}    المطور | Author: {config.PROJECT_INFO['author']}
{Fore.CYAN}{'='*60}{Style.RESET_ALL}
"""
        print(banner)
    
    def list_surahs(self, limit: int = 10):
        """
        عرض قائمة السور / List surahs
        """
        print(f"\n{Fore.CYAN}📚 قائمة السور | List of Surahs:{Style.RESET_ALL}\n")
        
        chapters = self.quran_api.get_chapters()
        
        if not chapters:
            print(f"{Fore.RED}❌ فشل في جلب قائمة السور{Style.RESET_ALL}")
            return
        
        # عرض السور / Display surahs
        display_chapters = chapters[:limit] if limit else chapters
        
        for chapter in display_chapters:
            number = chapter.get('id', 0)
            name_ar = chapter.get('name_arabic', '')
            name_en = chapter.get('name_simple', '')
            verses_count = chapter.get('verses_count', 0)
            
            print(f"{Fore.GREEN}{number:3d}. {Fore.YELLOW}{name_ar:20s} "
                  f"{Fore.WHITE}| {name_en:20s} "
                  f"{Fore.CYAN}({verses_count} آيات | verses){Style.RESET_ALL}")
        
        if limit and len(chapters) > limit:
            print(f"\n{Fore.YELLOW}... و {len(chapters) - limit} سورة أخرى{Style.RESET_ALL}")
            print(f"{Fore.WHITE}استخدم --all لعرض جميع السور{Style.RESET_ALL}")
    
    def get_surah_info(self, surah_number: int):
        """
        عرض معلومات سورة / Display surah info
        """
        chapter = self.quran_api.get_chapter_info(surah_number)
        
        if not chapter:
            print(f"{Fore.RED}❌ لم يتم العثور على السورة رقم {surah_number}{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}📖 معلومات السورة | Surah Information{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
        
        print(f"{Fore.YELLOW}الاسم بالعربية | Arabic Name:{Style.RESET_ALL} {chapter.get('name_arabic', '')}")
        print(f"{Fore.YELLOW}الاسم بالإنجليزية | English Name:{Style.RESET_ALL} {chapter.get('name_simple', '')}")
        print(f"{Fore.YELLOW}الرقم | Number:{Style.RESET_ALL} {chapter.get('id', '')}")
        print(f"{Fore.YELLOW}عدد الآيات | Verses Count:{Style.RESET_ALL} {chapter.get('verses_count', '')}")
        print(f"{Fore.YELLOW}مكان النزول | Revelation Place:{Style.RESET_ALL} {chapter.get('revelation_place', '')}")
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    
    def create_single_verse_video(
        self,
        surah_number: int,
        verse_number: int,
        output: Optional[str] = None
    ):
        """
        إنشاء فيديو لآية واحدة / Create video for single verse
        """
        if not MOVIEPY_AVAILABLE:
            print(f"{Fore.RED}❌ MoviePy مطلوب لإنشاء الفيديوهات{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}📝 pip install moviepy{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}🎬 إنشاء فيديو قرآني | Creating Quran Video{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
        
        # الحصول على معلومات السورة / Get surah info
        chapter = self.quran_api.get_chapter_info(surah_number)
        if not chapter:
            print(f"{Fore.RED}❌ السورة رقم {surah_number} غير موجودة{Style.RESET_ALL}")
            return
        
        surah_name = chapter.get('name_arabic', f'سورة {surah_number}')
        
        # الحصول على الآية / Get verse
        verses = self.quran_api.get_verses(surah_number, verse_number, verse_number)
        if not verses:
            print(f"{Fore.RED}❌ الآية رقم {verse_number} غير موجودة{Style.RESET_ALL}")
            return
        
        verse = verses[0]
        verse_text = self.quran_api.get_verse_text(verse)
        
        print(f"{Fore.YELLOW}السورة | Surah:{Style.RESET_ALL} {surah_name} ({surah_number})")
        print(f"{Fore.YELLOW}الآية | Verse:{Style.RESET_ALL} {verse_number}")
        print(f"{Fore.YELLOW}النص | Text:{Style.RESET_ALL}\n{verse_text}\n")
        
        # إنشاء الفيديو / Create video
        output_path = Path(output) if output else None
        
        result = self.video_creator.create_verse_video(
            verse_text=verse_text,
            verse_number=verse_number,
            surah_name=surah_name,
            surah_number=surah_number,
            output_path=output_path
        )
        
        if result:
            print(f"\n{Fore.GREEN}✅ تم إنشاء الفيديو بنجاح!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}📁 الموقع | Location: {result}{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}❌ فشل في إنشاء الفيديو{Style.RESET_ALL}")
    
    def create_range_video(
        self,
        surah_number: int,
        verse_start: int,
        verse_end: int,
        output: Optional[str] = None
    ):
        """
        إنشاء فيديو لمجموعة آيات / Create video for verse range
        """
        if not MOVIEPY_AVAILABLE:
            print(f"{Fore.RED}❌ MoviePy مطلوب لإنشاء الفيديوهات{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}📝 pip install moviepy{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}🎬 إنشاء فيديو لعدة آيات | Creating Multi-Verse Video{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
        
        # الحصول على معلومات السورة / Get surah info
        chapter = self.quran_api.get_chapter_info(surah_number)
        if not chapter:
            print(f"{Fore.RED}❌ السورة رقم {surah_number} غير موجودة{Style.RESET_ALL}")
            return
        
        surah_name = chapter.get('name_arabic', f'سورة {surah_number}')
        verses_count = chapter.get('verses_count', 0)
        
        # التحقق من صحة النطاق / Validate range
        if verse_end > verses_count:
            print(f"{Fore.YELLOW}⚠️  السورة تحتوي على {verses_count} آية فقط{Style.RESET_ALL}")
            verse_end = verses_count
        
        print(f"{Fore.YELLOW}السورة | Surah:{Style.RESET_ALL} {surah_name} ({surah_number})")
        print(f"{Fore.YELLOW}الآيات | Verses:{Style.RESET_ALL} {verse_start} - {verse_end}")
        print(f"{Fore.YELLOW}العدد | Count:{Style.RESET_ALL} {verse_end - verse_start + 1} آيات\n")
        
        # إنشاء الفيديو / Create video
        output_path = Path(output) if output else None
        
        result = self.video_creator.create_multiple_verses_video(
            surah_number=surah_number,
            verse_start=verse_start,
            verse_end=verse_end,
            output_path=output_path
        )
        
        if result:
            print(f"\n{Fore.GREEN}✅ تم إنشاء الفيديو بنجاح!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}📁 الموقع | Location: {result}{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}❌ فشل في إنشاء الفيديو{Style.RESET_ALL}")


# ========== Click CLI Interface ==========

@click.group()
@click.version_option(version=config.PROJECT_INFO['version'])
def cli():
    """
    منشئ فيديوهات القرآن الكريم - تطبيق احترافي لإنشاء فيديوهات قرآنية
    
    Quran Video Creator - Professional Quran video creation tool
    """
    pass

@cli.command()
@click.option('--all', 'show_all', is_flag=True, help='عرض جميع السور | Show all surahs')
def list(show_all):
    """عرض قائمة السور | List all surahs"""
    app = QuranVideoApp()
    app.display_banner()
    app.list_surahs(limit=None if show_all else 20)

@cli.command()
@click.argument('surah_number', type=int)
def info(surah_number):
    """عرض معلومات سورة | Display surah information"""
    app = QuranVideoApp()
    app.display_banner()
    app.get_surah_info(surah_number)

@cli.command()
@click.option('-s', '--surah', 'surah_number', required=True, type=int,
              help='رقم السورة | Surah number (1-114)')
@click.option('-v', '--verse', 'verse_number', required=True, type=int,
              help='رقم الآية | Verse number')
@click.option('-o', '--output', type=str, help='مسار حفظ الفيديو | Output file path')
def create(surah_number, verse_number, output):
    """
    إنشاء فيديو لآية واحدة | Create video for a single verse
    
    مثال | Example:
    
        python main.py create -s 1 -v 1
        
        python main.py create --surah 2 --verse 255 --output ayat_kursi.mp4
    """
    app = QuranVideoApp()
    app.display_banner()
    app.create_single_verse_video(surah_number, verse_number, output)

@cli.command()
@click.option('-s', '--surah', 'surah_number', required=True, type=int,
              help='رقم السورة | Surah number (1-114)')
@click.option('--start', 'verse_start', required=True, type=int,
              help='رقم الآية الأولى | First verse number')
@click.option('--end', 'verse_end', required=True, type=int,
              help='رقم الآية الأخيرة | Last verse number')
@click.option('-o', '--output', type=str, help='مسار حفظ الفيديو | Output file path')
def create_range(surah_number, verse_start, verse_end, output):
    """
    إنشاء فيديو لمجموعة آيات | Create video for a range of verses
    
    مثال | Example:
    
        python main.py create-range -s 1 --start 1 --end 7
        
        python main.py create-range --surah 1 --start 1 --end 7 --output fatiha.mp4
    """
    app = QuranVideoApp()
    app.display_banner()
    app.create_range_video(surah_number, verse_start, verse_end, output)

@cli.command()
def check():
    """فحص التثبيت والمتطلبات | Check installation and requirements"""
    app = QuranVideoApp()
    app.display_banner()
    
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}🔍 فحص المتطلبات | Checking Requirements{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    # فحص المكتبات / Check libraries
    checks = {
        "MoviePy": MOVIEPY_AVAILABLE,
        "Pillow (PIL)": True,
        "Requests": True,
        "gTTS": True,
        "Click": True,
        "Colorama": True,
    }
    
    try:
        from pydub import AudioSegment
        checks["PyDub"] = True
    except ImportError:
        checks["PyDub"] = False
    
    for lib, available in checks.items():
        status = f"{Fore.GREEN}✅ متوفر" if available else f"{Fore.RED}❌ غير متوفر"
        print(f"{lib:20s} {status}{Style.RESET_ALL}")
    
    # فحص API Keys
    print(f"\n{Fore.CYAN}🔑 API Keys:{Style.RESET_ALL}\n")
    
    pexels_key = config.PEXELS_API.get("api_key", "")
    pexels_status = f"{Fore.GREEN}✅ موجود" if pexels_key else f"{Fore.YELLOW}⚠️  غير موجود"
    print(f"Pexels API Key: {pexels_status}{Style.RESET_ALL}")
    
    if not pexels_key:
        print(f"{Fore.YELLOW}   📝 احصل على مفتاح مجاني من: https://www.pexels.com/api/{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}   📝 ثم أضفه في ملف .env: PEXELS_API_KEY=your_key{Style.RESET_ALL}")
    
    # فحص المجلدات / Check directories
    print(f"\n{Fore.CYAN}📁 المجلدات | Directories:{Style.RESET_ALL}\n")
    
    dirs = {
        "Output": config.OUTPUT_DIR,
        "Cache": config.CACHE_DIR,
        "Temp": config.TEMP_DIR,
        "Fonts": config.FONTS_DIR,
    }
    
    for name, path in dirs.items():
        exists = path.exists()
        status = f"{Fore.GREEN}✅ موجود" if exists else f"{Fore.RED}❌ غير موجود"
        print(f"{name:15s} {status:20s} {Fore.CYAN}{path}{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

@cli.command()
def examples():
    """عرض أمثلة الاستخدام | Show usage examples"""
    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}📚 أمثلة الاستخدام | Usage Examples{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
    
    examples_text = f"""
{Fore.YELLOW}1. عرض قائمة السور:{Style.RESET_ALL}
   {Fore.WHITE}python main.py list{Style.RESET_ALL}
   {Fore.WHITE}python main.py list --all{Style.RESET_ALL}

{Fore.YELLOW}2. عرض معلومات سورة:{Style.RESET_ALL}
   {Fore.WHITE}python main.py info 1{Style.RESET_ALL}           # سورة الفاتحة
   {Fore.WHITE}python main.py info 2{Style.RESET_ALL}           # سورة البقرة

{Fore.YELLOW}3. إنشاء فيديو لآية واحدة:{Style.RESET_ALL}
   {Fore.WHITE}python main.py create -s 1 -v 1{Style.RESET_ALL}                 # الفاتحة، الآية 1
   {Fore.WHITE}python main.py create -s 2 -v 255{Style.RESET_ALL}               # آية الكرسي
   {Fore.WHITE}python main.py create -s 112 -v 1 -o ikhlas.mp4{Style.RESET_ALL} # مع تحديد اسم الملف

{Fore.YELLOW}4. إنشاء فيديو لعدة آيات:{Style.RESET_ALL}
   {Fore.WHITE}python main.py create-range -s 1 --start 1 --end 7{Style.RESET_ALL}              # سورة الفاتحة كاملة
   {Fore.WHITE}python main.py create-range -s 112 --start 1 --end 4 -o ikhlas.mp4{Style.RESET_ALL} # سورة الإخلاص

{Fore.YELLOW}5. فحص التثبيت:{Style.RESET_ALL}
   {Fore.WHITE}python main.py check{Style.RESET_ALL}

{Fore.YELLOW}6. عرض المساعدة:{Style.RESET_ALL}
   {Fore.WHITE}python main.py --help{Style.RESET_ALL}
   {Fore.WHITE}python main.py create --help{Style.RESET_ALL}
   {Fore.WHITE}python main.py create-range --help{Style.RESET_ALL}
"""
    
    print(examples_text)
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")


if __name__ == '__main__':
    try:
        cli()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}⚠️  تم الإيقاف بواسطة المستخدم{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}❌ خطأ: {e}{Style.RESET_ALL}")
        if config.DEBUG:
            import traceback
            traceback.print_exc()
        sys.exit(1)
