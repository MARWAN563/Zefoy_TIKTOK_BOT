"""
Audio Handler
معالج الصوت - تحويل النص إلى صوت ومعالجة الملفات الصوتية
"""

from gtts import gTTS
from pathlib import Path
from typing import Optional
import hashlib
import time
import config

try:
    from pydub import AudioSegment
    from pydub.effects import normalize as audio_normalize
    PYDUB_AVAILABLE = True
except ImportError:
    PYDUB_AVAILABLE = False
    if config.VERBOSE:
        print("⚠️  pydub غير متوفر - بعض المميزات الصوتية محدودة")
        print("⚠️  pydub not available - some audio features limited")

class AudioHandler:
    """
    كلاس لمعالجة الصوت وتحويل النص إلى كلام
    Class for audio processing and text-to-speech
    """
    
    def __init__(self):
        self.cache_dir = config.CACHE_SETTINGS["audio_cache"]
        self.cache_dir.mkdir(exist_ok=True)
    
    def _get_cache_key(self, text: str) -> str:
        """
        إنشاء مفتاح كاش فريد للنص / Generate unique cache key for text
        """
        text_hash = hashlib.md5(text.encode('utf-8')).hexdigest()
        return f"audio_{text_hash}"
    
    def text_to_speech(
        self,
        text: str,
        output_path: Optional[Path] = None,
        lang: str = None,
        slow: bool = None,
        tld: str = None,
        use_cache: bool = True
    ) -> Optional[Path]:
        """
        تحويل النص إلى صوت باستخدام gTTS / Convert text to speech using gTTS
        
        Args:
            text: النص المراد تحويله
            output_path: مسار حفظ الملف (اختياري)
            lang: اللغة (افتراضي: ar)
            slow: سرعة بطيئة (افتراضي: False)
            tld: النطاق (افتراضي: com.sa)
            use_cache: استخدام الكاش
            
        Returns:
            مسار ملف الصوت / Path to audio file
        """
        # استخدام القيم الافتراضية من الإعدادات / Use default values from config
        lang = lang or config.AUDIO_SETTINGS["gtts_lang"]
        slow = slow if slow is not None else config.AUDIO_SETTINGS["gtts_slow"]
        tld = tld or config.AUDIO_SETTINGS["gtts_tld"]
        
        # التحقق من الكاش / Check cache
        cache_key = self._get_cache_key(text)
        cache_path = self.cache_dir / f"{cache_key}.mp3"
        
        if use_cache and cache_path.exists():
            if config.VERBOSE:
                print(f"✅ تم العثور على الصوت في الكاش")
            return cache_path
        
        # تحديد مسار الإخراج / Determine output path
        if output_path is None:
            output_path = cache_path
        
        try:
            if config.VERBOSE:
                print(f"🎤 جاري تحويل النص إلى صوت...")
            
            # إنشاء كائن gTTS / Create gTTS object
            tts = gTTS(text=text, lang=lang, slow=slow, tld=tld)
            
            # حفظ الملف / Save file
            tts.save(str(output_path))
            
            if config.VERBOSE:
                print(f"✅ تم إنشاء الملف الصوتي: {output_path}")
            
            return output_path
            
        except Exception as e:
            if config.DEBUG:
                print(f"❌ خطأ في تحويل النص إلى صوت: {e}")
            return None
    
    def get_audio_duration(self, audio_path: Path) -> float:
        """
        الحصول على مدة الملف الصوتي / Get audio file duration
        
        Args:
            audio_path: مسار ملف الصوت
            
        Returns:
            المدة بالثواني / Duration in seconds
        """
        if not PYDUB_AVAILABLE:
            # تقدير تقريبي بناءً على حجم الملف
            # Rough estimation based on file size
            file_size_mb = audio_path.stat().st_size / (1024 * 1024)
            estimated_duration = file_size_mb * 60  # تقدير تقريبي
            return estimated_duration
        
        try:
            audio = AudioSegment.from_file(str(audio_path))
            return len(audio) / 1000.0  # تحويل من ميلي ثانية إلى ثانية
        except Exception as e:
            if config.DEBUG:
                print(f"❌ خطأ في قراءة مدة الصوت: {e}")
            return 0.0
    
    def adjust_audio_speed(
        self,
        audio_path: Path,
        speed: float = 1.0,
        output_path: Optional[Path] = None
    ) -> Optional[Path]:
        """
        ضبط سرعة الصوت / Adjust audio speed
        
        Args:
            audio_path: مسار ملف الصوت
            speed: معامل السرعة (1.0 = عادي، 1.5 = أسرع، 0.5 = أبطأ)
            output_path: مسار الحفظ (اختياري)
            
        Returns:
            مسار الملف المعدل / Path to modified file
        """
        if not PYDUB_AVAILABLE:
            if config.VERBOSE:
                print("⚠️  تعديل السرعة يتطلب pydub")
            return audio_path
        
        try:
            audio = AudioSegment.from_file(str(audio_path))
            
            # تغيير السرعة / Change speed
            # ملاحظة: هذا يغير النغمة أيضاً
            if speed != 1.0:
                # تغيير معدل الإطار / Change frame rate
                sound_with_altered_frame_rate = audio._spawn(
                    audio.raw_data,
                    overrides={"frame_rate": int(audio.frame_rate * speed)}
                )
                # تحويل إلى معدل الإطار الأصلي / Convert to original frame rate
                audio = sound_with_altered_frame_rate.set_frame_rate(audio.frame_rate)
            
            # حفظ / Save
            if output_path is None:
                output_path = audio_path.parent / f"{audio_path.stem}_speed{speed}.mp3"
            
            audio.export(str(output_path), format="mp3")
            
            if config.VERBOSE:
                print(f"✅ تم ضبط سرعة الصوت: {output_path}")
            
            return output_path
            
        except Exception as e:
            if config.DEBUG:
                print(f"❌ خطأ في ضبط سرعة الصوت: {e}")
            return audio_path
    
    def add_background_music(
        self,
        voice_path: Path,
        music_path: Path,
        output_path: Optional[Path] = None,
        music_volume: float = None
    ) -> Optional[Path]:
        """
        إضافة موسيقى خلفية للصوت / Add background music to audio
        
        Args:
            voice_path: مسار ملف الصوت الرئيسي
            music_path: مسار ملف الموسيقى
            output_path: مسار الحفظ
            music_volume: مستوى صوت الموسيقى (0.0-1.0)
            
        Returns:
            مسار الملف الممزوج / Path to mixed file
        """
        if not PYDUB_AVAILABLE:
            if config.VERBOSE:
                print("⚠️  دمج الصوت يتطلب pydub")
            return voice_path
        
        music_volume = music_volume or config.AUDIO_SETTINGS["background_music_volume"]
        
        try:
            # تحميل الملفات / Load files
            voice = AudioSegment.from_file(str(voice_path))
            music = AudioSegment.from_file(str(music_path))
            
            # ضبط مستوى صوت الموسيقى / Adjust music volume
            music_db_change = 20 * (music_volume - 1)  # تحويل إلى ديسيبل
            music = music + music_db_change
            
            # جعل الموسيقى بنفس طول الصوت / Make music same length as voice
            if len(music) < len(voice):
                # تكرار الموسيقى إذا كانت أقصر / Loop music if shorter
                loops = (len(voice) // len(music)) + 1
                music = music * loops
            
            music = music[:len(voice)]  # قص الموسيقى لنفس الطول
            
            # دمج الصوت / Mix audio
            mixed = voice.overlay(music)
            
            # تطبيع الصوت / Normalize audio
            if config.AUDIO_SETTINGS.get("normalize", True):
                mixed = audio_normalize(mixed)
            
            # حفظ / Save
            if output_path is None:
                output_path = voice_path.parent / f"{voice_path.stem}_with_music.mp3"
            
            mixed.export(str(output_path), format="mp3")
            
            if config.VERBOSE:
                print(f"✅ تم دمج الموسيقى الخلفية: {output_path}")
            
            return output_path
            
        except Exception as e:
            if config.DEBUG:
                print(f"❌ خطأ في دمج الموسيقى: {e}")
            return voice_path
    
    def add_fade_effects(
        self,
        audio_path: Path,
        fade_in: float = None,
        fade_out: float = None,
        output_path: Optional[Path] = None
    ) -> Optional[Path]:
        """
        إضافة تأثيرات الظهور والاختفاء / Add fade in/out effects
        
        Args:
            audio_path: مسار ملف الصوت
            fade_in: مدة الظهور بالثواني
            fade_out: مدة الاختفاء بالثواني
            output_path: مسار الحفظ
            
        Returns:
            مسار الملف المعدل / Path to modified file
        """
        if not PYDUB_AVAILABLE:
            if config.VERBOSE:
                print("⚠️  تأثيرات الصوت تتطلب pydub")
            return audio_path
        
        fade_in = fade_in or config.AUDIO_SETTINGS["fade_in"]
        fade_out = fade_out or config.AUDIO_SETTINGS["fade_out"]
        
        try:
            audio = AudioSegment.from_file(str(audio_path))
            
            # تطبيق التأثيرات / Apply effects
            if fade_in > 0:
                audio = audio.fade_in(int(fade_in * 1000))
            
            if fade_out > 0:
                audio = audio.fade_out(int(fade_out * 1000))
            
            # حفظ / Save
            if output_path is None:
                output_path = audio_path.parent / f"{audio_path.stem}_faded.mp3"
            
            audio.export(str(output_path), format="mp3")
            
            if config.VERBOSE:
                print(f"✅ تم إضافة تأثيرات الصوت: {output_path}")
            
            return output_path
            
        except Exception as e:
            if config.DEBUG:
                print(f"❌ خطأ في إضافة تأثيرات الصوت: {e}")
            return audio_path
    
    def create_verse_audio(
        self,
        verse_text: str,
        verse_number: int,
        chapter_number: int,
        add_effects: bool = True
    ) -> Optional[Path]:
        """
        إنشاء ملف صوتي لآية قرآنية / Create audio file for Quran verse
        
        Args:
            verse_text: نص الآية
            verse_number: رقم الآية
            chapter_number: رقم السورة
            add_effects: إضافة تأثيرات صوتية
            
        Returns:
            مسار الملف الصوتي / Path to audio file
        """
        # إنشاء الصوت الأساسي / Create basic audio
        audio_path = self.text_to_speech(verse_text)
        
        if not audio_path:
            return None
        
        # إضافة تأثيرات إذا طُلب ذلك / Add effects if requested
        if add_effects and PYDUB_AVAILABLE:
            output_name = f"verse_{chapter_number}_{verse_number}.mp3"
            output_path = config.TEMP_DIR / output_name
            
            # إضافة تأثيرات الظهور والاختفاء / Add fade effects
            audio_path = self.add_fade_effects(
                audio_path,
                output_path=output_path
            )
        
        return audio_path


# مثال على الاستخدام / Usage example
if __name__ == "__main__":
    handler = AudioHandler()
    
    print("=" * 50)
    print("مثال على استخدام معالج الصوت")
    print("=" * 50)
    
    # مثال 1: تحويل نص إلى صوت
    print("\n1️⃣  تحويل نص عربي إلى صوت:")
    test_text = "بسم الله الرحمن الرحيم"
    audio_path = handler.text_to_speech(test_text)
    if audio_path:
        print(f"   ✅ تم إنشاء الملف: {audio_path}")
        duration = handler.get_audio_duration(audio_path)
        print(f"   ⏱️  المدة: {duration:.2f} ثانية")
    
    # مثال 2: إنشاء صوت لآية
    print("\n2️⃣  إنشاء صوت لآية قرآنية:")
    verse_text = "الحمد لله رب العالمين"
    verse_audio = handler.create_verse_audio(
        verse_text=verse_text,
        verse_number=2,
        chapter_number=1,
        add_effects=True
    )
    if verse_audio:
        print(f"   ✅ تم إنشاء صوت الآية: {verse_audio}")
    
    # مثال 3: التحقق من pydub
    print(f"\n3️⃣  حالة pydub: {'✅ متوفر' if PYDUB_AVAILABLE else '❌ غير متوفر'}")
    if not PYDUB_AVAILABLE:
        print("   📝 لتثبيت pydub:")
        print("   pip install pydub")
        print("   ⚠️  يتطلب أيضاً ffmpeg")
