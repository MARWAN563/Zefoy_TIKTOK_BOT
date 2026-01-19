"""
Quran API Integration
التكامل مع API القرآن الكريم من Quran.com
"""

import requests
import json
import time
from typing import Dict, List, Optional, Tuple
from pathlib import Path
from datetime import datetime, timedelta
import config

class QuranAPI:
    """
    كلاس للتعامل مع Quran.com API
    Class for interacting with Quran.com API
    """
    
    def __init__(self):
        self.base_url = config.QURAN_API["base_url"]
        self.cache_enabled = config.QURAN_API["cache_enabled"]
        self.cache_file = config.CACHE_SETTINGS["verses_cache"]
        self.cache = self._load_cache()
        
    def _load_cache(self) -> Dict:
        """تحميل الكاش من الملف / Load cache from file"""
        if self.cache_enabled and self.cache_file.exists():
            try:
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                if config.DEBUG:
                    print(f"Error loading cache: {e}")
                return {}
        return {}
    
    def _save_cache(self):
        """حفظ الكاش إلى الملف / Save cache to file"""
        if self.cache_enabled:
            try:
                with open(self.cache_file, 'w', encoding='utf-8') as f:
                    json.dump(self.cache, f, ensure_ascii=False, indent=2)
            except Exception as e:
                if config.DEBUG:
                    print(f"Error saving cache: {e}")
    
    def _get_cached(self, key: str) -> Optional[Dict]:
        """الحصول على بيانات من الكاش / Get data from cache"""
        if not self.cache_enabled:
            return None
            
        cached = self.cache.get(key)
        if cached:
            # التحقق من صلاحية الكاش / Check cache validity
            cache_time = datetime.fromisoformat(cached.get("timestamp", "2000-01-01"))
            cache_duration = timedelta(seconds=config.QURAN_API["cache_duration"])
            
            if datetime.now() - cache_time < cache_duration:
                return cached.get("data")
        
        return None
    
    def _set_cached(self, key: str, data: Dict):
        """حفظ بيانات في الكاش / Save data to cache"""
        if self.cache_enabled:
            self.cache[key] = {
                "timestamp": datetime.now().isoformat(),
                "data": data
            }
            self._save_cache()
    
    def _make_request(self, endpoint: str, params: Dict = None) -> Optional[Dict]:
        """
        إجراء طلب API / Make API request
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            if config.DEBUG:
                print(f"API request failed: {e}")
            return None
    
    def get_chapters(self, language: str = "ar") -> Optional[List[Dict]]:
        """
        الحصول على قائمة السور / Get list of chapters
        
        Args:
            language: اللغة (ar, en, etc)
            
        Returns:
            قائمة السور / List of chapters
        """
        cache_key = f"chapters_{language}"
        cached = self._get_cached(cache_key)
        
        if cached:
            return cached
        
        endpoint = config.QURAN_API["endpoints"]["chapters"]
        params = {"language": language}
        
        result = self._make_request(endpoint, params)
        
        if result and "chapters" in result:
            chapters = result["chapters"]
            self._set_cached(cache_key, chapters)
            return chapters
        
        return None
    
    def get_chapter_info(self, chapter_number: int, language: str = "ar") -> Optional[Dict]:
        """
        الحصول على معلومات سورة محددة / Get specific chapter info
        
        Args:
            chapter_number: رقم السورة (1-114)
            language: اللغة
            
        Returns:
            معلومات السورة / Chapter information
        """
        chapters = self.get_chapters(language)
        
        if chapters:
            for chapter in chapters:
                if chapter.get("id") == chapter_number:
                    return chapter
        
        return None
    
    def get_verses(
        self,
        chapter_number: int,
        verse_start: int = 1,
        verse_end: Optional[int] = None,
        translations: List[int] = None,
        language: str = "ar"
    ) -> Optional[List[Dict]]:
        """
        الحصول على آيات من سورة / Get verses from a chapter
        
        Args:
            chapter_number: رقم السورة (1-114)
            verse_start: رقم الآية الأولى
            verse_end: رقم الآية الأخيرة (اختياري)
            translations: قائمة معرفات الترجمات (اختياري)
            language: اللغة
            
        Returns:
            قائمة الآيات / List of verses
        """
        cache_key = f"verses_{chapter_number}_{verse_start}_{verse_end}_{language}"
        cached = self._get_cached(cache_key)
        
        if cached:
            return cached
        
        endpoint = f"{config.QURAN_API['endpoints']['verses']}/{chapter_number}"
        
        params = {
            "language": language,
            "words": "true",
            "page": 1,
            "per_page": 50,
        }
        
        if translations:
            params["translations"] = ",".join(map(str, translations))
        
        result = self._make_request(endpoint, params)
        
        if result and "verses" in result:
            verses = result["verses"]
            
            # تصفية الآيات حسب النطاق / Filter verses by range
            if verse_end:
                verses = [
                    v for v in verses
                    if verse_start <= v.get("verse_number", 0) <= verse_end
                ]
            else:
                verses = [
                    v for v in verses
                    if v.get("verse_number", 0) == verse_start
                ]
            
            self._set_cached(cache_key, verses)
            return verses
        
        return None
    
    def get_verse_text(self, verse: Dict, include_bismillah: bool = False) -> str:
        """
        استخراج نص الآية من بيانات الآية / Extract verse text from verse data
        
        Args:
            verse: بيانات الآية
            include_bismillah: إضافة البسملة
            
        Returns:
            نص الآية / Verse text
        """
        text = verse.get("text_uthmani", verse.get("text_imlaei", ""))
        
        # إزالة البسملة من بداية السورة إذا لزم الأمر
        # Remove bismillah from beginning if needed
        if not include_bismillah and text.startswith("بِسۡمِ"):
            parts = text.split(" ", 4)
            if len(parts) > 4:
                text = parts[4]
        
        return text.strip()
    
    def get_random_verse(self, language: str = "ar") -> Optional[Tuple[Dict, str]]:
        """
        الحصول على آية عشوائية / Get random verse
        
        Returns:
            (معلومات الآية، نص الآية) / (verse info, verse text)
        """
        import random
        
        # اختيار سورة عشوائية / Random chapter
        chapter_num = random.randint(1, 114)
        chapter_info = self.get_chapter_info(chapter_num, language)
        
        if not chapter_info:
            return None
        
        # اختيار آية عشوائية من السورة / Random verse from chapter
        verse_count = chapter_info.get("verses_count", 1)
        verse_num = random.randint(1, verse_count)
        
        verses = self.get_verses(chapter_num, verse_num, verse_num, language=language)
        
        if verses and len(verses) > 0:
            verse = verses[0]
            text = self.get_verse_text(verse)
            return verse, text
        
        return None
    
    def get_verse_range_texts(
        self,
        chapter_number: int,
        verse_start: int,
        verse_end: int,
        language: str = "ar"
    ) -> List[Tuple[int, str]]:
        """
        الحصول على نصوص مجموعة من الآيات / Get texts for a range of verses
        
        Returns:
            قائمة من (رقم الآية، نص الآية) / List of (verse_number, verse_text)
        """
        verses = self.get_verses(chapter_number, verse_start, verse_end, language=language)
        
        if not verses:
            return []
        
        result = []
        for verse in verses:
            verse_num = verse.get("verse_number", 0)
            text = self.get_verse_text(verse)
            result.append((verse_num, text))
        
        return result
    
    def search_verses(self, query: str, page: int = 1, per_page: int = 20) -> Optional[List[Dict]]:
        """
        البحث في القرآن / Search in Quran
        
        Args:
            query: نص البحث
            page: رقم الصفحة
            per_page: عدد النتائج في الصفحة
            
        Returns:
            نتائج البحث / Search results
        """
        endpoint = "/search"
        params = {
            "q": query,
            "page": page,
            "size": per_page,
        }
        
        result = self._make_request(endpoint, params)
        
        if result and "search" in result:
            return result["search"].get("results", [])
        
        return None


# مثال على الاستخدام / Usage example
if __name__ == "__main__":
    api = QuranAPI()
    
    # مثال 1: الحصول على قائمة السور
    print("=" * 50)
    print("مثال 1: قائمة أول 5 سور")
    chapters = api.get_chapters("ar")
    if chapters:
        for chapter in chapters[:5]:
            print(f"{chapter['id']}. {chapter['name_arabic']} - {chapter['name_simple']}")
    
    # مثال 2: الحصول على آية الكرسي
    print("\n" + "=" * 50)
    print("مثال 2: آية الكرسي (سورة البقرة، آية 255)")
    verses = api.get_verses(2, 255, 255)
    if verses:
        verse = verses[0]
        text = api.get_verse_text(verse)
        print(f"النص: {text}")
    
    # مثال 3: الحصول على أول 3 آيات من سورة الفاتحة
    print("\n" + "=" * 50)
    print("مثال 3: أول 3 آيات من سورة الفاتحة")
    verse_texts = api.get_verse_range_texts(1, 1, 3)
    for num, text in verse_texts:
        print(f"آية {num}: {text}")
    
    # مثال 4: آية عشوائية
    print("\n" + "=" * 50)
    print("مثال 4: آية عشوائية")
    random_result = api.get_random_verse()
    if random_result:
        verse, text = random_result
        chapter_id = verse.get("chapter_id")
        verse_num = verse.get("verse_number")
        print(f"سورة {chapter_id}، آية {verse_num}")
        print(f"النص: {text}")
