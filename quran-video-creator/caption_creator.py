"""
Caption Creator
منشئ النصوص - إنشاء نصوص احترافية للفيديوهات
"""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from typing import Tuple, Optional, List
import textwrap
import config

class CaptionCreator:
    """
    كلاس لإنشاء نصوص احترافية على الفيديوهات
    Class for creating professional captions on videos
    """
    
    def __init__(self):
        self.settings = config.CAPTION_SETTINGS
        self.resolution = config.VIDEO_SETTINGS["resolution"]
        self.font = self._load_font()
    
    def _load_font(self) -> ImageFont.FreeTypeFont:
        """
        تحميل الخط العربي / Load Arabic font
        """
        font_size = self.settings["font_size"]
        
        # قائمة الخطوط العربية الشائعة المتوفرة على أنظمة مختلفة
        # List of common Arabic fonts available on different systems
        arabic_fonts = [
            # Windows Arabic fonts
            "C:/Windows/Fonts/arial.ttf",
            "C:/Windows/Fonts/tahoma.ttf",
            "C:/Windows/Fonts/DejaVuSans.ttf",
            
            # Linux Arabic fonts
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf",
            "/usr/share/fonts/truetype/amiri/Amiri-Regular.ttf",
            
            # macOS Arabic fonts
            "/Library/Fonts/Arial.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
        ]
        
        # محاولة تحميل أول خط متوفر / Try to load first available font
        for font_path in arabic_fonts:
            try:
                font = ImageFont.truetype(font_path, font_size)
                if config.VERBOSE:
                    print(f"✅ تم تحميل الخط: {font_path}")
                return font
            except (OSError, IOError):
                continue
        
        # استخدام الخط الافتراضي إذا لم يتم العثور على خطوط عربية
        # Use default font if no Arabic fonts found
        if config.VERBOSE:
            print("⚠️  لم يتم العثور على خطوط عربية، استخدام الخط الافتراضي")
        return ImageFont.load_default()
    
    def _wrap_arabic_text(self, text: str, max_width: int) -> List[str]:
        """
        تقسيم النص العربي إلى أسطر / Wrap Arabic text into lines
        
        Args:
            text: النص المراد تقسيمه
            max_width: العرض الأقصى بالبكسل
            
        Returns:
            قائمة الأسطر / List of lines
        """
        words = text.split()
        lines = []
        current_line = []
        
        # استخدام ImageDraw مؤقت لقياس النص / Use temporary ImageDraw to measure text
        temp_img = Image.new('RGB', (100, 100))
        temp_draw = ImageDraw.Draw(temp_img)
        
        for word in words:
            # إضافة الكلمة للسطر الحالي / Add word to current line
            test_line = ' '.join(current_line + [word])
            
            # قياس عرض السطر / Measure line width
            bbox = temp_draw.textbbox((0, 0), test_line, font=self.font)
            text_width = bbox[2] - bbox[0]
            
            if text_width <= max_width:
                current_line.append(word)
            else:
                # السطر ممتلئ، ابدأ سطر جديد / Line full, start new line
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
        
        # إضافة آخر سطر / Add last line
        if current_line:
            lines.append(' '.join(current_line))
        
        return lines if lines else [text]
    
    def create_text_image(
        self,
        text: str,
        position: str = None,
        font_color: str = None,
        stroke_color: str = None,
        stroke_width: int = None,
        background_color: Optional[str] = None,
        background_opacity: float = 0.5
    ) -> Image.Image:
        """
        إنشاء صورة تحتوي على النص / Create image with text
        
        Args:
            text: النص المراد عرضه
            position: موضع النص (top, center, bottom)
            font_color: لون الخط
            stroke_color: لون الحدود
            stroke_width: عرض الحدود
            background_color: لون الخلفية (اختياري)
            background_opacity: شفافية الخلفية
            
        Returns:
            صورة PIL / PIL Image
        """
        # استخدام القيم الافتراضية / Use default values
        position = position or self.settings["text_position"]
        font_color = font_color or self.settings["font_color"]
        stroke_color = stroke_color or self.settings["stroke_color"]
        stroke_width = stroke_width or self.settings["stroke_width"]
        
        width, height = self.resolution
        
        # إنشاء صورة شفافة / Create transparent image
        img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # تقسيم النص إلى أسطر / Wrap text into lines
        max_text_width = int(width * 0.9)  # استخدام 90% من العرض
        lines = self._wrap_arabic_text(text, max_text_width)
        
        # حساب الارتفاع الكلي للنص / Calculate total text height
        line_spacing = self.settings["line_spacing"]
        total_height = 0
        line_heights = []
        
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=self.font)
            line_height = bbox[3] - bbox[1]
            line_heights.append(line_height)
            total_height += line_height
        
        # إضافة المسافات بين الأسطر / Add spacing between lines
        total_height += (len(lines) - 1) * (line_heights[0] * line_spacing if line_heights else 0)
        
        # تحديد موضع Y الأولي / Determine initial Y position
        if position == "top":
            y = self.settings["margin_top"]
        elif position == "bottom":
            y = height - self.settings["margin_bottom"] - total_height
        else:  # center
            y = (height - total_height) // 2
        
        # رسم خلفية للنص إذا طُلب ذلك / Draw text background if requested
        if background_color:
            padding = 20
            bg_y1 = y - padding
            bg_y2 = y + total_height + padding
            bg_alpha = int(255 * background_opacity)
            
            # تحويل اللون إلى RGB / Convert color to RGB
            if isinstance(background_color, str):
                if background_color.startswith('#'):
                    # تحويل hex إلى RGB
                    bg_rgb = tuple(int(background_color[i:i+2], 16) for i in (1, 3, 5))
                else:
                    bg_rgb = (0, 0, 0)  # افتراضي أسود
            else:
                bg_rgb = background_color
            
            draw.rectangle(
                [(0, bg_y1), (width, bg_y2)],
                fill=(*bg_rgb, bg_alpha)
            )
        
        # رسم كل سطر / Draw each line
        current_y = y
        for i, line in enumerate(lines):
            # حساب موضع X للتوسيط / Calculate X position for centering
            bbox = draw.textbbox((0, 0), line, font=self.font)
            text_width = bbox[2] - bbox[0]
            x = (width - text_width) // 2
            
            # رسم النص مع الحدود / Draw text with stroke
            draw.text(
                (x, current_y),
                line,
                font=self.font,
                fill=font_color,
                stroke_width=stroke_width,
                stroke_fill=stroke_color
            )
            
            # الانتقال للسطر التالي / Move to next line
            if i < len(line_heights) - 1:
                current_y += line_heights[i] + (line_heights[i] * line_spacing)
        
        return img
    
    def create_verse_caption(
        self,
        verse_text: str,
        verse_number: Optional[int] = None,
        surah_name: Optional[str] = None,
        include_reference: bool = True
    ) -> Image.Image:
        """
        إنشاء caption لآية قرآنية / Create caption for Quran verse
        
        Args:
            verse_text: نص الآية
            verse_number: رقم الآية
            surah_name: اسم السورة
            include_reference: إضافة المرجع (السورة والآية)
            
        Returns:
            صورة Caption / Caption image
        """
        # تنسيق النص / Format text
        display_text = verse_text
        
        if include_reference and verse_number and surah_name:
            display_text = f"{verse_text}\n﴿ {surah_name} - {verse_number} ﴾"
        
        # إنشاء الصورة / Create image
        return self.create_text_image(
            text=display_text,
            position="center",
            background_color=(0, 0, 0),
            background_opacity=0.4
        )
    
    def save_caption(self, caption: Image.Image, output_path: Path) -> bool:
        """
        حفظ caption كصورة / Save caption as image
        
        Args:
            caption: صورة Caption
            output_path: مسار الحفظ
            
        Returns:
            True إذا نجح الحفظ / True if save succeeded
        """
        try:
            caption.save(str(output_path), "PNG")
            
            if config.VERBOSE:
                print(f"✅ تم حفظ Caption: {output_path}")
            
            return True
            
        except Exception as e:
            if config.DEBUG:
                print(f"❌ خطأ في حفظ Caption: {e}")
            return False
    
    def create_animated_caption_frames(
        self,
        text: str,
        duration: float,
        fps: int = None,
        animation_type: str = "fade"
    ) -> List[Image.Image]:
        """
        إنشاء إطارات متحركة للـ caption / Create animated caption frames
        
        Args:
            text: النص
            duration: المدة بالثواني
            fps: معدل الإطارات
            animation_type: نوع الحركة (fade, slide, zoom)
            
        Returns:
            قائمة الإطارات / List of frames
        """
        fps = fps or config.VIDEO_SETTINGS["fps"]
        total_frames = int(duration * fps)
        frames = []
        
        # إنشاء الصورة الأساسية / Create base image
        base_caption = self.create_text_image(text)
        
        if animation_type == "fade":
            # تأثير الظهور التدريجي / Fade effect
            fade_duration = self.settings["fade_duration"]
            fade_frames = int(fade_duration * fps)
            
            for i in range(total_frames):
                if i < fade_frames:
                    # Fade in
                    alpha = int(255 * (i / fade_frames))
                elif i > total_frames - fade_frames:
                    # Fade out
                    alpha = int(255 * ((total_frames - i) / fade_frames))
                else:
                    # Full opacity
                    alpha = 255
                
                # تطبيق الشفافية / Apply transparency
                frame = base_caption.copy()
                frame.putalpha(alpha)
                frames.append(frame)
        else:
            # لا توجد حركة - استخدام نفس الصورة / No animation - use same image
            frames = [base_caption] * total_frames
        
        return frames


# مثال على الاستخدام / Usage example
if __name__ == "__main__":
    creator = CaptionCreator()
    
    print("=" * 50)
    print("مثال على استخدام منشئ النصوص")
    print("=" * 50)
    
    # مثال 1: إنشاء caption بسيط
    print("\n1️⃣  إنشاء caption بسيط:")
    test_text = "بسم الله الرحمن الرحيم"
    caption = creator.create_text_image(test_text)
    print(f"   ✅ تم إنشاء caption بحجم: {caption.size}")
    
    # مثال 2: إنشاء caption لآية
    print("\n2️⃣  إنشاء caption لآية قرآنية:")
    verse_text = "الحمد لله رب العالمين"
    verse_caption = creator.create_verse_caption(
        verse_text=verse_text,
        verse_number=2,
        surah_name="الفاتحة",
        include_reference=True
    )
    print(f"   ✅ تم إنشاء caption للآية بحجم: {verse_caption.size}")
    
    # مثال 3: حفظ caption
    print("\n3️⃣  حفظ caption:")
    output_path = config.TEMP_DIR / "test_caption.png"
    success = creator.save_caption(verse_caption, output_path)
    if success:
        print(f"   ✅ تم حفظ Caption في: {output_path}")
    
    # مثال 4: إنشاء إطارات متحركة
    print("\n4️⃣  إنشاء إطارات متحركة:")
    frames = creator.create_animated_caption_frames(
        text="الرحمن الرحيم",
        duration=2.0,
        fps=30,
        animation_type="fade"
    )
    print(f"   ✅ تم إنشاء {len(frames)} إطار")
