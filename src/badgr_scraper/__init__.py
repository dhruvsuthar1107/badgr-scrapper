"""Badgr Scraper Package.

A comprehensive Playwright-based web scraper for extracting badge information 
from any Badgr issuer. This tool can scrape badges from any organization 
using the Badgr platform.

Features:
- Universal Badgr support for any issuer
- Smart resume functionality
- Comprehensive error handling
- Organized output structure
- Detailed logging and progress tracking
"""

__version__ = "2.0.0"
__author__ = "Dhruv Satish Suthar"
__description__ = "Playwright-based Badgr badge scraper"

# Import main function for easy access
try:
    from .scraper import scrape_badgr_issuer_complete
    __all__ = ["scrape_badgr_issuer_complete"]
except ImportError:
    # Fallback to legacy import if scraper.py doesn't exist yet
    __all__ = []

