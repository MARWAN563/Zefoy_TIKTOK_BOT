"""
Video Sources Manager
مدير مصادر الفيديو - تحميل فيديوهات خلفية من Pexels
"""

import requests
import random
import json
from typing import Dict, List, Optional
from pathlib import Path
import time
from urllib.request import urlretrieve
import config

class VideoSourceManager:
    """
    كلاس لإدارة تحميل الفيديوهات من Pexels API
    Class for managing video downloads from Pexels API
    """
    
    def __init__(self):
        self.api_key = config.PEXELS_API.get("api_key", "")
        self.base_url = config.PEXELS_API["base_url"]
        self.cache_enabled = config.PEXELS_API["cache_enabled"]
        self.cache_file = config.CACHE_SETTINGS["videos_cache"]
        self.cache = self._load_cache()
        
        if not self.api_key:
            print("⚠️  تحذير: لم يتم تعيين PEXELS_API_KEY")
            print("⚠️  Warning: PEXELS_API_KEY not set")
            print("📝 يمكنك الحصول على مفتاح مجاني من: https://www.pexels.com/api/")
            print("📝 Get a free API key from: https://www.pexels.com/api/")
    
    def _load_cache(self) -> Dict:
        """تحميل الكاش من الملف / Load cache from file"""
        if self.cache_enabled and self.cache_file.exists():
            try:
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                if config.DEBUG:
                    print(f"Error loading video cache: {e}")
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
                    print(f"Error saving video cache: {e}")
    
    def _get_headers(self) -> Dict[str, str]:
        """الحصول على رؤوس الطلب / Get request headers"""
        return {
            "Authorization": self.api_key
        }
    
    def search_videos(
        self,
        query: str,
        orientation: str = "portrait",
        size: str = "large",
        per_page: int = 10,
        page: int = 1
    ) -> Optional[List[Dict]]:
        """
        البحث عن فيديوهات على Pexels / Search for videos on Pexels
        
        Args:
            query: كلمة البحث
            orientation: الاتجاه (portrait, landscape, square)
            size: الحجم (large, medium, small)
            per_page: عدد النتائج في الصفحة
            page: رقم الصفحة
            
        Returns:
            قائمة الفيديوهات / List of videos
        """
        if not self.api_key:
            return None
        
        # التحقق من الكاش / Check cache
        cache_key = f"search_{query}_{orientation}_{size}"
        if cache_key in self.cache:
            if config.VERBOSE:
                print(f"✅ تم العثور على فيديوهات في الكاش لـ: {query}")
            return self.cache[cache_key]
        
        url = f"{self.base_url}/videos/search"
        params = {
            "query": query,
            "orientation": orientation,
            "size": size,
            "per_page": per_page,
            "page": page,
        }
        
        try:
            response = requests.get(url, headers=self._get_headers(), params=params, timeout=15)
            response.raise_for_status()
            
            data = response.json()
            videos = data.get("videos", [])
            
            # حفظ في الكاش / Save to cache
            if videos:
                self.cache[cache_key] = videos
                self._save_cache()
            
            return videos
            
        except requests.exceptions.RequestException as e:
            if config.DEBUG:
                print(f"❌ خطأ في البحث عن الفيديوهات: {e}")
            return None
    
    def get_popular_videos(
        self,
        orientation: str = "portrait",
        size: str = "large",
        per_page: int = 15
    ) -> Optional[List[Dict]]:
        """
        الحصول على فيديوهات شائعة / Get popular videos
        """
        if not self.api_key:
            return None
        
        url = f"{self.base_url}/videos/popular"
        params = {
            "orientation": orientation,
            "size": size,
            "per_page": per_page,
        }
        
        try:
            response = requests.get(url, headers=self._get_headers(), params=params, timeout=15)
            response.raise_for_status()
            
            data = response.json()
            return data.get("videos", [])
            
        except requests.exceptions.RequestException as e:
            if config.DEBUG:
                print(f"❌ خطأ في جلب الفيديوهات الشائعة: {e}")
            return None
    
    def get_best_video_quality(self, video: Dict) -> Optional[Dict]:
        """
        الحصول على أفضل جودة متاحة للفيديو / Get best available video quality
        
        Args:
            video: بيانات الفيديو من Pexels
            
        Returns:
            معلومات الفيديو بأفضل جودة / Best quality video info
        """
        video_files = video.get("video_files", [])
        
        if not video_files:
            return None
        
        # ترتيب حسب الجودة (width, height) / Sort by quality
        sorted_files = sorted(
            video_files,
            key=lambda x: (x.get("width", 0), x.get("height", 0)),
            reverse=True
        )
        
        # البحث عن فيديو عمودي مناسب / Look for suitable portrait video
        for file in sorted_files:
            width = file.get("width", 0)
            height = file.get("height", 0)
            
            # التحقق من أنه فيديو عمودي (portrait)
            # Check if it's portrait orientation
            if height > width:
                return file
        
        # إذا لم يوجد فيديو عمودي، استخدم أعلى جودة متاحة
        # If no portrait video, use highest quality available
        return sorted_files[0]
    
    def download_video(
        self,
        video_url: str,
        output_path: Path,
        progress_callback=None
    ) -> bool:
        """
        تحميل الفيديو / Download video
        
        Args:
            video_url: رابط الفيديو
            output_path: مسار حفظ الفيديو
            progress_callback: دالة callback للتقدم (اختياري)
            
        Returns:
            True إذا نجح التحميل / True if download succeeded
        """
        try:
            if config.VERBOSE:
                print(f"📥 جاري تحميل الفيديو من: {video_url}")
            
            # استخدام urlretrieve للتحميل مع إمكانية تتبع التقدم
            def report_progress(block_num, block_size, total_size):
                if progress_callback and total_size > 0:
                    percent = (block_num * block_size / total_size) * 100
                    progress_callback(min(percent, 100))
            
            urlretrieve(video_url, output_path, reporthook=report_progress)
            
            if config.VERBOSE:
                print(f"✅ تم تحميل الفيديو بنجاح إلى: {output_path}")
            
            return True
            
        except Exception as e:
            if config.DEBUG:
                print(f"❌ خطأ في تحميل الفيديو: {e}")
            return False
    
    def get_random_background_video(
        self,
        category: Optional[str] = None,
        download: bool = True
    ) -> Optional[Path]:
        """
        الحصول على فيديو خلفية عشوائي / Get random background video
        
        Args:
            category: فئة البحث (اختياري)
            download: تحميل الفيديو مباشرة
            
        Returns:
            مسار الفيديو المحمل أو None / Path to downloaded video or None
        """
        # اختيار كلمة مفتاحية عشوائية إذا لم يتم تحديد فئة
        # Choose random keyword if no category specified
        if not category:
            keywords = config.PEXELS_API["search_keywords"]
            category = random.choice(keywords)
        
        if config.VERBOSE:
            print(f"🔍 البحث عن فيديوهات بكلمة: {category}")
        
        # البحث عن فيديوهات / Search for videos
        videos = self.search_videos(
            query=category,
            orientation=config.PEXELS_API["orientation"],
            size=config.PEXELS_API["size"],
            per_page=config.PEXELS_API["videos_per_page"]
        )
        
        if not videos:
            # محاولة الحصول على فيديوهات شائعة كبديل
            # Try to get popular videos as fallback
            if config.VERBOSE:
                print("⚠️  لم يتم العثور على نتائج، جاري جلب الفيديوهات الشائعة...")
            videos = self.get_popular_videos(
                orientation=config.PEXELS_API["orientation"],
                size=config.PEXELS_API["size"]
            )
        
        if not videos:
            print("❌ لم يتم العثور على أي فيديوهات")
            return None
        
        # اختيار فيديو عشوائي / Choose random video
        video = random.choice(videos)
        video_info = self.get_best_video_quality(video)
        
        if not video_info:
            print("❌ لم يتم العثور على جودة مناسبة للفيديو")
            return None
        
        video_url = video_info.get("link")
        
        if not download:
            return video_url
        
        # تحميل الفيديو / Download video
        video_id = video.get("id", int(time.time()))
        output_filename = f"background_{video_id}.mp4"
        output_path = config.TEMP_DIR / output_filename
        
        # التحقق إذا كان الفيديو محمل مسبقاً / Check if already downloaded
        if output_path.exists():
            if config.VERBOSE:
                print(f"✅ الفيديو موجود مسبقاً: {output_path}")
            return output_path
        
        # تحميل الفيديو / Download video
        success = self.download_video(video_url, output_path)
        
        if success:
            return output_path
        
        return None
    
    def cleanup_temp_videos(self):
        """
        حذف الفيديوهات المؤقتة / Clean up temporary videos
        """
        try:
            for video_file in config.TEMP_DIR.glob("background_*.mp4"):
                video_file.unlink()
                if config.VERBOSE:
                    print(f"🗑️  تم حذف: {video_file.name}")
        except Exception as e:
            if config.DEBUG:
                print(f"خطأ في حذف الملفات المؤقتة: {e}")


# مثال على الاستخدام / Usage example
if __name__ == "__main__":
    manager = VideoSourceManager()
    
    print("=" * 50)
    print("مثال على استخدام مدير مصادر الفيديو")
    print("=" * 50)
    
    # مثال 1: البحث عن فيديوهات
    print("\n1️⃣  البحث عن فيديوهات 'nature':")
    videos = manager.search_videos("nature", per_page=3)
    if videos:
        for i, video in enumerate(videos[:3], 1):
            print(f"   {i}. {video.get('url')} - {video.get('width')}x{video.get('height')}")
    
    # مثال 2: الحصول على فيديو عشوائي
    print("\n2️⃣  الحصول على فيديو خلفية عشوائي:")
    if manager.api_key:
        video_path = manager.get_random_background_video(download=True)
        if video_path:
            print(f"   ✅ تم تحميل الفيديو: {video_path}")
    else:
        print("   ⚠️  يرجى تعيين PEXELS_API_KEY أولاً")
