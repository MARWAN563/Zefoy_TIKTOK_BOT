# Contributing to Quran Video Creator
# المساهمة في منشئ فيديوهات القرآن الكريم

<div dir="rtl">

## شكراً لاهتمامك بالمساهمة!

نرحب بجميع المساهمات التي تساعد على تحسين هذا المشروع.

## كيفية المساهمة

### 1. الإبلاغ عن الأخطاء

إذا وجدت خطأ، يرجى:
- التحقق من أن الخطأ لم يُبلغ عنه مسبقاً في [Issues](https://github.com/yourusername/quran-video-creator/issues)
- إنشاء Issue جديد مع:
  - وصف واضح للمشكلة
  - خطوات إعادة إنتاج الخطأ
  - النتيجة المتوقعة والفعلية
  - إصدار Python ونظام التشغيل

### 2. اقتراح ميزات جديدة

لاقتراح ميزة جديدة:
- افتح Issue جديد مع تسمية "Feature Request"
- اشرح الميزة المقترحة بالتفصيل
- اشرح لماذا هذه الميزة مفيدة

### 3. المساهمة بالكود

#### خطوات المساهمة:

1. **Fork المشروع**
   ```bash
   # انقر على زر Fork في GitHub
   ```

2. **Clone النسخة الخاصة بك**
   ```bash
   git clone https://github.com/your-username/quran-video-creator.git
   cd quran-video-creator
   ```

3. **إنشاء فرع جديد**
   ```bash
   git checkout -b feature/amazing-feature
   ```

4. **تثبيت المتطلبات**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # أو
   venv\Scripts\activate  # Windows
   
   pip install -r requirements.txt
   ```

5. **إجراء التغييرات**
   - اتبع أسلوب الكود الموجود
   - أضف تعليقات واضحة (بالعربية والإنجليزية إن أمكن)
   - تأكد من أن الكود يعمل

6. **اختبار التغييرات**
   ```bash
   python main.py check
   # اختبر الميزة الجديدة
   ```

7. **Commit التغييرات**
   ```bash
   git add .
   git commit -m "Add amazing feature"
   ```

8. **Push إلى GitHub**
   ```bash
   git push origin feature/amazing-feature
   ```

9. **إنشاء Pull Request**
   - اذهب إلى صفحة المشروع على GitHub
   - انقر "New Pull Request"
   - اشرح التغييرات التي أجريتها

### 4. معايير الكود

#### Python Style Guide

- اتبع [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- استخدم أسماء متغيرات واضحة
- أضف docstrings للدوال والكلاسات
- أضف type hints حيثما أمكن

#### مثال:

```python
def create_verse_video(
    self,
    verse_text: str,
    verse_number: int,
    surah_name: str,
    output_path: Optional[Path] = None
) -> Optional[Path]:
    """
    إنشاء فيديو لآية قرآنية / Create video for Quran verse
    
    Args:
        verse_text: نص الآية / Verse text
        verse_number: رقم الآية / Verse number
        surah_name: اسم السورة / Surah name
        output_path: مسار الحفظ / Output path
        
    Returns:
        مسار الفيديو المُنشأ / Path to created video
    """
    # Implementation
    pass
```

#### التعليقات

- أضف تعليقات بالعربية والإنجليزية للوضوح
- استخدم الصيغة: `# العربية / English`

```python
# تحميل الفيديو الخلفي / Load background video
video_clip = VideoFileClip(str(background_path))
```

### 5. مجالات المساهمة

نرحب بالمساهمات في:

- **إضافة ميزات جديدة**
  - دعم خطوط عربية إضافية
  - تأثيرات فيديو جديدة
  - خيارات تخصيص إضافية

- **تحسين الأداء**
  - تحسين سرعة معالجة الفيديو
  - تحسين استخدام الذاكرة
  - تحسين الـ Caching

- **إصلاح الأخطاء**
  - إصلاح bugs موجودة
  - تحسين معالجة الأخطاء

- **تحسين التوثيق**
  - تحسين README
  - إضافة أمثلة جديدة
  - ترجمة التوثيق

- **الاختبار**
  - إضافة unit tests
  - إضافة integration tests

## قواعد السلوك

- كن محترماً ومهذباً مع الجميع
- ركز على الملاحظات البناءة
- تذكر أن هذا مشروع إسلامي - حافظ على الأدب

## الأسئلة؟

إذا كان لديك أي أسئلة، لا تتردد في:
- فتح Issue
- التواصل عبر GitHub Discussions

---

شكراً لمساهمتك! 🌟

</div>

---

## Thank You for Your Interest in Contributing!

We welcome all contributions that help improve this project.

## How to Contribute

### 1. Report Bugs

If you find a bug, please:
- Check that the bug hasn't been reported in [Issues](https://github.com/yourusername/quran-video-creator/issues)
- Create a new Issue with:
  - Clear description of the problem
  - Steps to reproduce the bug
  - Expected and actual results
  - Python version and operating system

### 2. Suggest New Features

To suggest a new feature:
- Open a new Issue with "Feature Request" label
- Explain the proposed feature in detail
- Explain why this feature would be useful

### 3. Contribute Code

Please see the Arabic section above for detailed contribution guidelines.

## Code of Conduct

- Be respectful and polite to everyone
- Focus on constructive feedback
- Remember this is an Islamic project - maintain proper etiquette

## Questions?

If you have any questions, feel free to:
- Open an Issue
- Contact via GitHub Discussions

---

Thank you for your contribution! 🌟
