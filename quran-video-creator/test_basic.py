#!/usr/bin/env python3
"""
Basic Test Script for Quran Video Creator
سكريبت اختبار أساسي لمنشئ فيديوهات القرآن الكريم

This script tests the basic functionality without creating actual videos.
"""

import sys
from pathlib import Path

# Add the project directory to the path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """اختبار الاستيراد / Test imports"""
    print("\n" + "="*60)
    print("🔍 Testing imports...")
    print("="*60)
    
    try:
        import config
        print("✅ config imported successfully")
    except Exception as e:
        print(f"❌ Failed to import config: {e}")
        return False
    
    try:
        from quran_api import QuranAPI
        print("✅ quran_api imported successfully")
    except Exception as e:
        print(f"❌ Failed to import quran_api: {e}")
        return False
    
    try:
        from video_sources import VideoSourceManager
        print("✅ video_sources imported successfully")
    except Exception as e:
        print(f"❌ Failed to import video_sources: {e}")
        return False
    
    try:
        from audio_handler import AudioHandler
        print("✅ audio_handler imported successfully")
    except Exception as e:
        print(f"❌ Failed to import audio_handler: {e}")
        return False
    
    try:
        from caption_creator import CaptionCreator
        print("✅ caption_creator imported successfully")
    except Exception as e:
        print(f"❌ Failed to import caption_creator: {e}")
        return False
    
    try:
        from video_creator import VideoCreator, MOVIEPY_AVAILABLE
        print(f"✅ video_creator imported successfully (MoviePy: {MOVIEPY_AVAILABLE})")
    except Exception as e:
        print(f"❌ Failed to import video_creator: {e}")
        return False
    
    return True

def test_quran_api():
    """اختبار Quran API / Test Quran API"""
    print("\n" + "="*60)
    print("📖 Testing Quran API...")
    print("="*60)
    
    try:
        from quran_api import QuranAPI
        
        api = QuranAPI()
        print("✅ QuranAPI initialized")
        
        # Test getting chapters
        chapters = api.get_chapters("ar")
        if chapters and len(chapters) > 0:
            print(f"✅ Got {len(chapters)} chapters")
            print(f"   First chapter: {chapters[0].get('name_arabic', 'N/A')}")
        else:
            print("⚠️  No chapters returned")
        
        # Test getting chapter info
        chapter = api.get_chapter_info(1)
        if chapter:
            print(f"✅ Got chapter 1 info: {chapter.get('name_arabic', 'N/A')}")
        else:
            print("⚠️  No chapter info returned")
        
        # Test getting verse
        verses = api.get_verses(1, 1, 1)
        if verses and len(verses) > 0:
            print(f"✅ Got verse 1:1")
            text = api.get_verse_text(verses[0])
            print(f"   Text: {text[:50]}..." if len(text) > 50 else f"   Text: {text}")
        else:
            print("⚠️  No verses returned")
        
        return True
        
    except Exception as e:
        print(f"❌ Quran API test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_audio_handler():
    """اختبار Audio Handler / Test Audio Handler"""
    print("\n" + "="*60)
    print("🎤 Testing Audio Handler...")
    print("="*60)
    
    try:
        from audio_handler import AudioHandler
        
        handler = AudioHandler()
        print("✅ AudioHandler initialized")
        
        # Test text to speech (without actually creating file)
        print("✅ AudioHandler ready for TTS")
        
        return True
        
    except Exception as e:
        print(f"❌ Audio Handler test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_caption_creator():
    """اختبار Caption Creator / Test Caption Creator"""
    print("\n" + "="*60)
    print("📝 Testing Caption Creator...")
    print("="*60)
    
    try:
        from caption_creator import CaptionCreator
        
        creator = CaptionCreator()
        print("✅ CaptionCreator initialized")
        
        # Test creating caption
        caption = creator.create_text_image("بسم الله الرحمن الرحيم")
        if caption:
            print(f"✅ Caption created with size: {caption.size}")
        else:
            print("⚠️  Caption creation returned None")
        
        return True
        
    except Exception as e:
        print(f"❌ Caption Creator test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_config():
    """اختبار Config / Test Config"""
    print("\n" + "="*60)
    print("⚙️  Testing Configuration...")
    print("="*60)
    
    try:
        import config
        
        print(f"✅ Project: {config.PROJECT_INFO['name']} v{config.PROJECT_INFO['version']}")
        print(f"✅ Output Dir: {config.OUTPUT_DIR}")
        print(f"✅ Cache Dir: {config.CACHE_DIR}")
        print(f"✅ Temp Dir: {config.TEMP_DIR}")
        
        # Check if directories exist
        for dir_name, dir_path in [
            ("Output", config.OUTPUT_DIR),
            ("Cache", config.CACHE_DIR),
            ("Temp", config.TEMP_DIR),
            ("Fonts", config.FONTS_DIR),
        ]:
            if dir_path.exists():
                print(f"✅ {dir_name} directory exists")
            else:
                print(f"⚠️  {dir_name} directory does not exist (will be created)")
        
        return True
        
    except Exception as e:
        print(f"❌ Config test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("\n" + "="*60)
    print("🧪 Quran Video Creator - Basic Tests")
    print("="*60)
    
    results = {
        "Imports": test_imports(),
        "Config": test_config(),
        "Quran API": test_quran_api(),
        "Audio Handler": test_audio_handler(),
        "Caption Creator": test_caption_creator(),
    }
    
    print("\n" + "="*60)
    print("📊 Test Results Summary")
    print("="*60)
    
    for test_name, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name:20s} {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 All tests passed!")
    else:
        print("⚠️  Some tests failed. Please check the output above.")
    print("="*60 + "\n")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
