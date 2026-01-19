# 🎬 START HERE | ابدأ من هنا

<div align="center">

<h1>📖 منشئ فيديوهات القرآن الكريم</h1>
<h1>Quran Video Creator</h1>

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Status](https://img.shields.io/badge/status-production%20ready-success.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

**مشروع احترافي كامل لإنشاء فيديوهات قرآنية عالية الجودة**

**Complete Professional Project for Creating High-Quality Quran Videos**

</div>

---

## 🚀 Quick Start | البدء السريع (3 خطوات)

<div dir="rtl">

### الخطوة 1: التثبيت

```bash
# Windows
install.bat

# Linux/Mac
chmod +x install.sh && ./install.sh
```

### الخطوة 2: إضافة API Key

1. سجل في [Pexels](https://www.pexels.com/api/) (مجاني)
2. احصل على API Key
3. افتح `.env` وأضف: `PEXELS_API_KEY=your_key`

### الخطوة 3: إنشاء أول فيديو

```bash
python main.py create -s 1 -v 1
```

**🎉 تهانينا! لقد أنشأت أول فيديو قرآني!**

</div>

---

## 📚 Complete Documentation | التوثيق الكامل

<div dir="rtl">

### للمبتدئين | For Beginners

| الملف | الوصف | متى تقرأه |
|-------|-------|-----------|
| [📖 README.md](README.md) | **التوثيق الرئيسي** | ابدأ هنا للفهم الشامل |
| [⚡ QUICKSTART.md](QUICKSTART.md) | **البدء السريع** | للبدء في 5 دقائق |
| [🎮 COMMANDS.md](COMMANDS.md) | **مرجع الأوامر** | لمعرفة جميع الأوامر |

### للمطورين | For Developers

| الملف | الوصف | متى تقرأه |
|-------|-------|-----------|
| [📁 PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | **هيكل المشروع** | لفهم بنية الكود |
| [🤝 CONTRIBUTING.md](CONTRIBUTING.md) | **إرشادات المساهمة** | للمساهمة في المشروع |
| [📊 PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | **ملخص شامل** | لنظرة عامة كاملة |

### مراجع إضافية | Additional References

| الملف | الوصف | متى تقرأه |
|-------|-------|-----------|
| [📚 INDEX.md](INDEX.md) | **الفهرس الشامل** | للوصول السريع لكل شيء |
| [📝 CHANGELOG.md](CHANGELOG.md) | **سجل التغييرات** | لمعرفة التحديثات |

</div>

---

## 🎯 What Can You Do? | ماذا يمكنك أن تفعل؟

<div dir="rtl">

### ✅ إنشاء فيديوهات قرآنية

- ✅ فيديو لآية واحدة
- ✅ فيديو لعدة آيات
- ✅ فيديو لسورة كاملة
- ✅ فيديوهات بجودة HD (1080x1920)
- ✅ نصوص عربية احترافية
- ✅ صوت واضح باللهجة السعودية

### ✅ التخصيص الكامل

- ✅ اختيار السورة والآيات
- ✅ تخصيص الخطوط والألوان
- ✅ تحديد جودة الفيديو
- ✅ إضافة موسيقى خلفية
- ✅ تغيير موضع النصوص

### ✅ سهولة الاستخدام

- ✅ واجهة سطر أوامر بسيطة
- ✅ أوامر واضحة ومباشرة
- ✅ رسائل بالعربية والإنجليزية
- ✅ أمثلة جاهزة ومدمجة

</div>

---

## 🎬 Example Commands | أمثلة الأوامر

```bash
# 1. Check installation
python main.py check

# 2. List surahs
python main.py list

# 3. Create single verse video
python main.py create -s 1 -v 1

# 4. Create Ayat al-Kursi video
python main.py create -s 2 -v 255

# 5. Create complete Al-Fatihah
python main.py create-range -s 1 --start 1 --end 7

# 6. Create Al-Ikhlas with custom filename
python main.py create-range -s 112 --start 1 --end 4 -o ikhlas.mp4

# 7. Show all examples
python main.py examples
```

---

## 📁 Project Structure | هيكل المشروع

```
quran-video-creator/
│
├── 📄 Core Files (الملفات الأساسية)
│   ├── main.py              🚀 CLI interface
│   ├── config.py            ⚙️  Configuration
│   ├── quran_api.py         📖 Quran API
│   ├── video_sources.py     🎬 Video manager
│   ├── audio_handler.py     🎤 Audio processor
│   ├── caption_creator.py   📝 Caption creator
│   └── video_creator.py     🎥 Video assembler
│
├── 📚 Documentation (التوثيق)
│   ├── README.md            📖 Main docs
│   ├── QUICKSTART.md        ⚡ Quick start
│   ├── COMMANDS.md          🎮 Command reference
│   ├── PROJECT_STRUCTURE.md 📁 Structure guide
│   ├── PROJECT_SUMMARY.md   📊 Full summary
│   ├── CONTRIBUTING.md      🤝 Contribution guide
│   ├── CHANGELOG.md         📝 Change log
│   ├── INDEX.md            📚 Complete index
│   └── START_HERE.md       🏁 This file
│
├── 🔧 Setup Files (ملفات الإعداد)
│   ├── requirements.txt     📦 Dependencies
│   ├── setup.py            📦 Package setup
│   ├── install.sh          🐧 Linux/Mac installer
│   ├── install.bat         🪟 Windows installer
│   ├── .env.example        🔑 Environment template
│   └── .gitignore          🚫 Git ignore
│
├── 🧪 Testing (الاختبار)
│   └── test_basic.py        🧪 Basic tests
│
└── 📁 Directories (المجلدات)
    ├── output/              🎬 Generated videos
    ├── cache/              💾 Cache files
    ├── temp/               ⏳ Temporary files
    └── fonts/              🔤 Arabic fonts
```

---

## 🌟 Features | المميزات

<div dir="rtl">

### ✨ المميزات الرئيسية

| الميزة | الوصف |
|--------|-------|
| 🌍 **دعم عربي كامل** | نصوص عربية بتشكيل صحيح |
| 🎨 **Captions احترافية** | تأثيرات بصرية متقدمة |
| 🎬 **فيديوهات HD** | من Pexels مجاناً |
| 🎤 **صوت احترافي** | gTTS بلهجة سعودية |
| ⚡ **سريع وسهل** | 3 خطوات فقط |
| 💾 **Caching ذكي** | لتوفير الوقت |
| 🔧 **قابل للتخصيص** | كل شيء قابل للتعديل |
| 📱 **Portrait 9:16** | مناسب للسوشيال ميديا |

</div>

---

## 📊 Statistics | الإحصائيات

```
📝 إجمالي السطور | Total Lines:      4,500+
🐍 ملفات Python | Python Files:     9
📚 ملفات التوثيق | Documentation:     9  
📦 المكتبات | Libraries:             8+
🌐 APIs | APIs:                       2
⭐ المميزات | Features:               50+
🎮 الأوامر | CLI Commands:            6
```

---

## 🆘 Need Help? | تحتاج مساعدة؟

<div dir="rtl">

### للمشاكل التقنية

1. ✅ شغل `python main.py check`
2. ✅ راجع [README.md](README.md) قسم حل المشاكل
3. ✅ افتح [Issue](https://github.com/yourusername/quran-video-creator/issues) على GitHub

### للأسئلة

1. ✅ اقرأ [QUICKSTART.md](QUICKSTART.md)
2. ✅ شاهد [COMMANDS.md](COMMANDS.md)
3. ✅ شغل `python main.py examples`

</div>

---

## 🎓 Learning Path | مسار التعلم

<div dir="rtl">

### 🥉 المستوى الأول: مبتدئ

```
1. اقرأ START_HERE.md (هذا الملف) ✅
2. اقرأ QUICKSTART.md
3. نفذ التثبيت
4. أنشئ أول فيديو
5. جرب الأوامر الأساسية
```

### 🥈 المستوى الثاني: متوسط

```
1. اقرأ README.md بالكامل
2. اقرأ COMMANDS.md
3. خصص الإعدادات في config.py
4. أنشئ فيديوهات متقدمة
5. استكشف خيارات التخصيص
```

### 🥇 المستوى الثالث: متقدم

```
1. اقرأ PROJECT_STRUCTURE.md
2. افهم الكود والبنية
3. اقرأ CONTRIBUTING.md
4. ساهم في المشروع
5. طور ميزات جديدة
```

</div>

---

## 🚦 Status | الحالة

<div dir="rtl">

✅ **المشروع جاهز للإنتاج**

- ✅ جميع الملفات الأساسية مكتملة
- ✅ التوثيق شامل وكامل
- ✅ الاختبارات الأساسية تعمل
- ✅ سكريبتات التثبيت جاهزة
- ✅ أمثلة ودروس متوفرة

**يمكنك البدء الآن!**

</div>

---

## 🎯 Next Steps | الخطوات التالية

<div dir="rtl">

### للمستخدمين الجدد:

1. ⬇️ **ثبت المشروع** - شغل `install.sh` أو `install.bat`
2. 🔑 **أضف API Key** - سجل في Pexels وأضف المفتاح
3. ✅ **تحقق من التثبيت** - شغل `python main.py check`
4. 🎬 **أنشئ أول فيديو** - شغل `python main.py create -s 1 -v 1`
5. 📚 **استكشف المزيد** - اقرأ التوثيق الكامل

### للمطورين:

1. 📖 **افهم البنية** - اقرأ PROJECT_STRUCTURE.md
2. 🔍 **استكشف الكود** - افتح الملفات وتعلم
3. 🤝 **ساهم** - اقرأ CONTRIBUTING.md
4. 💡 **طور** - أضف ميزات جديدة
5. 📢 **شارك** - ساعد الآخرين

</div>

---

## 🌟 Showcase | اعرض إبداعك

<div dir="rtl">

إذا استخدمت هذا المشروع لإنشاء فيديوهات قرآنية، نحب أن نرى إبداعك!

- 📸 شارك على Twitter/X مع هاشتاغ #QuranVideoCreator
- 📺 شارك على YouTube وأضف رابط المشروع
- 🌟 اعطِ المشروع نجمة على GitHub
- 💬 شارك تجربتك في Issues

</div>

---

<div align="center">

## 💝 Support the Project | دعم المشروع

If you find this project helpful:

⭐ **Star** it on GitHub  
🐛 **Report** bugs and issues  
💡 **Suggest** features  
🤝 **Contribute** code  
📢 **Share** with others  

---

<h2>بارك الله فيكم وجزاكم الله خيراً</h2>
<h2>May Allah Bless You and Reward You</h2>

---

**Made with ❤️ for the Holy Quran**

**صُنع بـ ❤️ للقرآن الكريم**

---

<h3>🌟 Now Go Create Amazing Quran Videos! 🌟</h3>
<h3>🌟 الآن انطلق لإنشاء فيديوهات قرآنية رائعة! 🌟</h3>

</div>
