"""
Setup script for Quran Video Creator
سكريبت التثبيت لمنشئ فيديوهات القرآن الكريم
"""

from setuptools import setup, find_packages
from pathlib import Path

# قراءة README / Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

# قراءة المتطلبات / Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    requirements = [
        line.strip()
        for line in requirements_file.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="quran-video-creator",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Professional Quran video creator with Arabic support",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/quran-video-creator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Video",
        "Topic :: Religion",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Natural Language :: Arabic",
        "Natural Language :: English",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "quran-video=main:cli",
        ],
    },
    include_package_data=True,
    keywords="quran, video, creator, arabic, islamic, text-to-speech, moviepy",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/quran-video-creator/issues",
        "Source": "https://github.com/yourusername/quran-video-creator",
        "Documentation": "https://github.com/yourusername/quran-video-creator#readme",
    },
)
