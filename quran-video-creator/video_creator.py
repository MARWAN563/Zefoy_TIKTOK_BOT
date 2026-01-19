"""
Video Creator
منشئ الفيديو - تجميع الفيديو والصوت والنصوص
"""

from pathlib import Path
from typing import Optional, Tuple, List
from datetime import datetime
import config

try:
    from moviepy.editor import (
        VideoFileClip, AudioFileClip, ImageClip, CompositeVideoClip,
        concatenate_videoclips, CompositeAudioClip
    )
    from moviepy.video.fx.all import fadein, fadeout
    MOVIEPY_AVAILABLE = True
except ImportError:
    MOVIEPY_AVAILABLE = False
    print("❌ MoviePy غير متوفر - يرجى تثبيته")
    print("❌ MoviePy not available - please install it")
    print("📝 pip install moviepy")

from quran_api import QuranAPI
from video_sources import VideoSourceManager
from audio_handler import AudioHandler
from caption_creator import CaptionCreator

class VideoCreator:
    """
    كلاس لإنشاء فيديوهات قرآنية كاملة
    Class for creating complete Quran videos
    """
    
    def __init__(self):
        if not MOVIEPY_AVAILABLE:
            raise ImportError("MoviePy is required for video creation")
        
        self.quran_api = QuranAPI()
        self.video_manager = VideoSourceManager()
        self.audio_handler = AudioHandler()
        self.caption_creator = CaptionCreator()
    
    def _resize_and_crop_video(
        self,
        video_clip: VideoFileClip,
        target_size: Tuple[int, int]
    ) -> VideoFileClip:
        """
        تغيير حجم وقص الفيديو للحجم المطلوب / Resize and crop video to target size
        
        Args:
            video_clip: مقطع الفيديو
            target_size: الحجم المستهدف (width, height)
            
        Returns:
            مقطع الفيديو المعدل / Modified video clip
        """
        target_width, target_height = target_size
        target_ratio = target_height / target_width
        
        # حساب نسبة الفيديو الأصلي / Calculate original video ratio
        video_ratio = video_clip.h / video_clip.w
        
        if video_ratio > target_ratio:
            # الفيديو أطول من المطلوب - قص من الأعلى والأسفل
            # Video is taller - crop top and bottom
            new_height = int(video_clip.w * target_ratio)
            y_center = video_clip.h / 2
            y1 = int(y_center - new_height / 2)
            y2 = int(y_center + new_height / 2)
            video_clip = video_clip.crop(y1=y1, y2=y2)
        else:
            # الفيديو أعرض من المطلوب - قص من اليمين واليسار
            # Video is wider - crop left and right
            new_width = int(video_clip.h / target_ratio)
            x_center = video_clip.w / 2
            x1 = int(x_center - new_width / 2)
            x2 = int(x_center + new_width / 2)
            video_clip = video_clip.crop(x1=x1, x2=x2)
        
        # تغيير الحجم للحجم المستهدف / Resize to target size
        video_clip = video_clip.resize(target_size)
        
        return video_clip
    
    def create_verse_video(
        self,
        verse_text: str,
        verse_number: int,
        surah_name: str,
        surah_number: int,
        background_video_path: Optional[Path] = None,
        audio_path: Optional[Path] = None,
        output_path: Optional[Path] = None,
        duration: Optional[float] = None
    ) -> Optional[Path]:
        """
        إنشاء فيديو لآية واحدة / Create video for single verse
        
        Args:
            verse_text: نص الآية
            verse_number: رقم الآية
            surah_name: اسم السورة
            surah_number: رقم السورة
            background_video_path: مسار فيديو الخلفية (اختياري)
            audio_path: مسار ملف الصوت (اختياري)
            output_path: مسار حفظ الفيديو
            duration: مدة الفيديو (اختياري)
            
        Returns:
            مسار الفيديو المُنشأ / Path to created video
        """
        try:
            if config.VERBOSE:
                print(f"\n{'='*50}")
                print(f"📹 إنشاء فيديو للآية {verse_number} من سورة {surah_name}")
                print(f"{'='*50}")
            
            # 1. الحصول على فيديو الخلفية / Get background video
            if not background_video_path:
                if config.VERBOSE:
                    print("📥 جاري تحميل فيديو خلفية...")
                background_video_path = self.video_manager.get_random_background_video()
                
                if not background_video_path:
                    print("❌ فشل في الحصول على فيديو خلفية")
                    return None
            
            # 2. إنشاء الصوت / Create audio
            if not audio_path:
                if config.VERBOSE:
                    print("🎤 جاري إنشاء الصوت...")
                audio_path = self.audio_handler.create_verse_audio(
                    verse_text=verse_text,
                    verse_number=verse_number,
                    chapter_number=surah_number
                )
                
                if not audio_path:
                    print("❌ فشل في إنشاء الصوت")
                    return None
            
            # 3. تحديد مدة الفيديو / Determine video duration
            if not duration:
                duration = self.audio_handler.get_audio_duration(audio_path)
                # إضافة وقت إضافي للراحة / Add extra time for pause
                duration += 1.0
            
            if config.VERBOSE:
                print(f"⏱️  مدة الفيديو: {duration:.2f} ثانية")
            
            # 4. إنشاء caption / Create caption
            if config.VERBOSE:
                print("📝 جاري إنشاء النصوص...")
            caption_image = self.caption_creator.create_verse_caption(
                verse_text=verse_text,
                verse_number=verse_number,
                surah_name=surah_name,
                include_reference=True
            )
            
            # حفظ caption كصورة مؤقتة / Save caption as temporary image
            caption_path = config.TEMP_DIR / f"caption_{surah_number}_{verse_number}.png"
            self.caption_creator.save_caption(caption_image, caption_path)
            
            # 5. تجميع الفيديو / Assemble video
            if config.VERBOSE:
                print("🎬 جاري تجميع الفيديو...")
            
            # تحميل الفيديو الخلفي / Load background video
            video_clip = VideoFileClip(str(background_video_path))
            
            # تغيير حجم وقص الفيديو / Resize and crop video
            target_size = config.VIDEO_SETTINGS["resolution"]
            video_clip = self._resize_and_crop_video(video_clip, target_size)
            
            # ضبط مدة الفيديو / Set video duration
            if video_clip.duration < duration:
                # تكرار الفيديو إذا كان أقصر / Loop video if shorter
                loops = int(duration / video_clip.duration) + 1
                video_clip = concatenate_videoclips([video_clip] * loops)
            
            video_clip = video_clip.subclip(0, duration)
            
            # إضافة تأثيرات الظهور والاختفاء / Add fade effects
            fade_duration = config.CAPTION_SETTINGS["fade_duration"]
            video_clip = fadein(video_clip, fade_duration)
            video_clip = fadeout(video_clip, fade_duration)
            
            # إضافة caption / Add caption
            caption_clip = ImageClip(str(caption_path)).set_duration(duration)
            
            # دمج الفيديو مع caption / Composite video with caption
            final_video = CompositeVideoClip([video_clip, caption_clip])
            
            # 6. إضافة الصوت / Add audio
            audio_clip = AudioFileClip(str(audio_path))
            final_video = final_video.set_audio(audio_clip)
            
            # 7. تصدير الفيديو / Export video
            if not output_path:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = config.EXPORT_SETTINGS["filename_format"].format(
                    surah_name=surah_name,
                    ayah_number=verse_number,
                    timestamp=timestamp
                )
                output_path = config.OUTPUT_DIR / f"{filename}.mp4"
            
            if config.VERBOSE:
                print(f"💾 جاري التصدير إلى: {output_path}")
            
            final_video.write_videofile(
                str(output_path),
                fps=config.VIDEO_SETTINGS["fps"],
                codec=config.VIDEO_SETTINGS["codec"],
                audio_codec=config.VIDEO_SETTINGS["audio_codec"],
                bitrate=config.VIDEO_SETTINGS["bitrate"],
                verbose=config.VERBOSE,
                logger='bar' if config.VERBOSE else None
            )
            
            # 8. تنظيف الموارد / Cleanup resources
            video_clip.close()
            audio_clip.close()
            final_video.close()
            
            # حذف الملفات المؤقتة / Delete temporary files
            if caption_path.exists():
                caption_path.unlink()
            
            if config.VERBOSE:
                print(f"\n✅ تم إنشاء الفيديو بنجاح!")
                print(f"📁 الموقع: {output_path}")
            
            return output_path
            
        except Exception as e:
            if config.DEBUG:
                import traceback
                print(f"❌ خطأ في إنشاء الفيديو:")
                traceback.print_exc()
            else:
                print(f"❌ خطأ: {e}")
            return None
    
    def create_multiple_verses_video(
        self,
        surah_number: int,
        verse_start: int,
        verse_end: int,
        output_path: Optional[Path] = None
    ) -> Optional[Path]:
        """
        إنشاء فيديو لعدة آيات / Create video for multiple verses
        
        Args:
            surah_number: رقم السورة
            verse_start: رقم الآية الأولى
            verse_end: رقم الآية الأخيرة
            output_path: مسار حفظ الفيديو
            
        Returns:
            مسار الفيديو المُنشأ / Path to created video
        """
        try:
            # الحصول على معلومات السورة / Get surah info
            surah_info = self.quran_api.get_chapter_info(surah_number)
            if not surah_info:
                print(f"❌ لم يتم العثور على السورة رقم {surah_number}")
                return None
            
            surah_name = surah_info.get("name_arabic", f"سورة {surah_number}")
            
            # الحصول على الآيات / Get verses
            verse_texts = self.quran_api.get_verse_range_texts(
                surah_number, verse_start, verse_end
            )
            
            if not verse_texts:
                print(f"❌ لم يتم العثور على الآيات")
                return None
            
            if config.VERBOSE:
                print(f"\n📖 إنشاء فيديو لـ {len(verse_texts)} آية من {surah_name}")
            
            # إنشاء فيديو لكل آية / Create video for each verse
            video_clips = []
            
            for verse_num, verse_text in verse_texts:
                if config.VERBOSE:
                    print(f"\n--- الآية {verse_num} ---")
                
                # إنشاء فيديو مؤقت للآية / Create temporary video for verse
                temp_output = config.TEMP_DIR / f"temp_verse_{surah_number}_{verse_num}.mp4"
                
                verse_video = self.create_verse_video(
                    verse_text=verse_text,
                    verse_number=verse_num,
                    surah_name=surah_name,
                    surah_number=surah_number,
                    output_path=temp_output
                )
                
                if verse_video:
                    video_clips.append(str(verse_video))
            
            if not video_clips:
                print("❌ فشل في إنشاء فيديوهات الآيات")
                return None
            
            # دمج جميع الفيديوهات / Concatenate all videos
            if config.VERBOSE:
                print(f"\n🔗 جاري دمج {len(video_clips)} فيديو...")
            
            clips = [VideoFileClip(clip) for clip in video_clips]
            final_video = concatenate_videoclips(clips, method="compose")
            
            # تحديد مسار الإخراج / Determine output path
            if not output_path:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{surah_name}_ayat_{verse_start}-{verse_end}_{timestamp}.mp4"
                output_path = config.OUTPUT_DIR / filename
            
            # تصدير الفيديو النهائي / Export final video
            if config.VERBOSE:
                print(f"💾 جاري التصدير إلى: {output_path}")
            
            final_video.write_videofile(
                str(output_path),
                fps=config.VIDEO_SETTINGS["fps"],
                codec=config.VIDEO_SETTINGS["codec"],
                audio_codec=config.VIDEO_SETTINGS["audio_codec"],
                bitrate=config.VIDEO_SETTINGS["bitrate"],
                verbose=config.VERBOSE,
                logger='bar' if config.VERBOSE else None
            )
            
            # تنظيف / Cleanup
            for clip in clips:
                clip.close()
            final_video.close()
            
            # حذف الفيديوهات المؤقتة / Delete temporary videos
            for video_path in video_clips:
                Path(video_path).unlink()
            
            if config.VERBOSE:
                print(f"\n✅ تم إنشاء الفيديو الكامل بنجاح!")
                print(f"📁 الموقع: {output_path}")
            
            return output_path
            
        except Exception as e:
            if config.DEBUG:
                import traceback
                print(f"❌ خطأ في إنشاء الفيديو:")
                traceback.print_exc()
            else:
                print(f"❌ خطأ: {e}")
            return None


# مثال على الاستخدام / Usage example
if __name__ == "__main__":
    if not MOVIEPY_AVAILABLE:
        print("❌ MoviePy مطلوب لتشغيل هذا المثال")
        print("📝 pip install moviepy")
    else:
        creator = VideoCreator()
        
        print("=" * 50)
        print("مثال على استخدام منشئ الفيديو")
        print("=" * 50)
        
        # مثال: إنشاء فيديو لآية الكرسي
        print("\n📹 إنشاء فيديو لآية الكرسي (سورة البقرة، آية 255):")
        
        # الحصول على الآية / Get verse
        verses = creator.quran_api.get_verses(2, 255, 255)
        if verses:
            verse = verses[0]
            verse_text = creator.quran_api.get_verse_text(verse)
            
            # إنشاء الفيديو / Create video
            output = creator.create_verse_video(
                verse_text=verse_text,
                verse_number=255,
                surah_name="البقرة",
                surah_number=2
            )
            
            if output:
                print(f"\n✅ نجح! الفيديو في: {output}")
        else:
            print("❌ فشل في جلب الآية")
