#!/usr/bin/env python3
"""
Setup script for Badgr Scraper package.
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="badgr-scrapper",
    version="2.0.0",
    author="Dhruv Satish Suthar",
    author_email="dhruv@oneorigin.us",
    description="Universal Playwright-based scraper for fetching Badgr badge JSON from any issuer URL",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/dhruvsuthar1107/badgr-scrapper",
    project_urls={
        "Bug Reports": "https://github.com/dhruvsuthar1107/badgr-scrapper/issues",
        "Source": "https://github.com/dhruvsuthar1107/badgr-scrapper",
        "Documentation": "https://github.com/dhruvsuthar1107/badgr-scrapper#readme",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Internet :: WWW/HTTP :: Browsers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "badgr-scrapper=badgr_scraper.cli:main",
        ],
    },
    keywords="badgr badges scraper playwright web-scraping digital-credentials",
    include_package_data=True,
    zip_safe=False,
)
