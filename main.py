#!/usr/bin/env python3
"""
Badgr Scraper - Main entry point

A Playwright-based web scraper for extracting badge information from any Badgr issuer.
This is the main entry point for the scraper application.
"""

import sys
import asyncio
import logging

def main():
    """Main entry point using the Badgr scraper package."""
    
    if len(sys.argv) < 2:
        print_banner()
        print_usage()
        sys.exit(1)

    issuer_url = sys.argv[1]
    output_dir = "./scraped_badges"
    show_browser = False
    log_level = logging.INFO

    # Parse additional arguments
    for arg in sys.argv[2:]:
        if arg == "--show-browser":
            show_browser = True
        elif arg == "--verbose" or arg == "-v":
            log_level = logging.DEBUG
        elif not arg.startswith("--"):
            output_dir = arg

    # Validate issuer URL
    if not issuer_url.startswith(('http://', 'https://')):
        print("❌ Error: Invalid issuer URL. Must start with http:// or https://")
        sys.exit(1)

    if '/issuers/' not in issuer_url or '/badges' not in issuer_url:
        print("❌ Error: Invalid Badgr issuer URL format.")
        print("Expected format: https://[domain]/public/issuers/[ISSUER_ID]/badges")
        sys.exit(1)

    print_banner()
    print(f"🎯 Target: {issuer_url}")
    print(f"📁 Output: {output_dir}")
    print(f"🔍 Browser: {'Visible' if show_browser else 'Headless'}")
    print(f"📝 Logging: {'Debug' if log_level == logging.DEBUG else 'Info'}")
    print()

    try:
        # Try to import from the new package structure first
        try:
            from src.badgr_scraper.scraper import scrape_badgr_issuer_complete
        except ImportError:
            # Fallback to legacy import
            from badgr_scraper import scrape_badgr_issuer_complete

        # Run the async scraper
        successful, failed = asyncio.run(
            scrape_badgr_issuer_complete(issuer_url, output_dir, show_browser, log_level)
        )

        if successful > 0:
            print(f"\n🎉 Scraping completed successfully!")
            print(f"✅ {successful} badges scraped")
            if failed > 0:
                print(f"❌ {failed} badges failed")
            return 0
        else:
            print(f"\n❌ Scraping failed - no badges were scraped")
            return 1

    except KeyboardInterrupt:
        print("\n\n⚠️  Scraping interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        if log_level == logging.DEBUG:
            import traceback
            traceback.print_exc()
        sys.exit(1)


def print_banner():
    """Print the application banner."""
    print("=" * 60)
    print("🎖️   BADGR SCRAPER v2.0.0")
    print("=" * 60)
    print("Universal Badgr badge scraper for any issuer")
    print()


def print_usage():
    """Print usage information."""
    print("Usage: python main.py <issuer_url> [output_directory] [options]")
    print()
    print("Arguments:")
    print("  issuer_url        Badgr issuer URL (required)")
    print("  output_directory  Directory to save scraped data (default: ./scraped_badges)")
    print()
    print("Options:")
    print("  --show-browser    Show browser window during scraping")
    print("  --verbose, -v     Enable verbose logging")
    print("  -h, --help        Show this help message")
    print()
    print("Examples:")
    print("  python main.py https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges")
    print("  python main.py https://example.badgr.com/public/issuers/ISSUER_ID/badges ./my_badges")
    print("  python main.py https://badgr.com/public/issuers/ISSUER_ID/badges --show-browser --verbose")
    print()
    print("For more information, visit: https://github.com/dhruvsuthar1107/badgr-scrapper")


if __name__ == '__main__':
    sys.exit(main())
