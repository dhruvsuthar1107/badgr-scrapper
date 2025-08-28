#!/usr/bin/env python3
"""Command-line interface for the Badgr scraper."""

from __future__ import annotations

import sys
import asyncio
import logging
from pathlib import Path

def main(argv: list[str] | None = None) -> int:
    """Main CLI entry point."""
    if argv is None:
        argv = sys.argv[1:]

    if len(argv) < 1 or argv[0] in ("-h", "--help"):
        print_banner()
        print_usage()
        return 1

    issuer_url = argv[0]
    output_dir = "./scraped_badges"
    show_browser = False
    log_level = logging.INFO

    # Parse additional arguments
    for arg in argv[1:]:
        if arg == "--show-browser":
            show_browser = True
        elif arg in ("--verbose", "-v"):
            log_level = logging.DEBUG
        elif not arg.startswith("--"):
            output_dir = arg

    # Validate issuer URL
    if not issuer_url.startswith(('http://', 'https://')):
        print("❌ Error: Invalid issuer URL. Must start with http:// or https://")
        return 1

    if '/issuers/' not in issuer_url or '/badges' not in issuer_url:
        print("❌ Error: Invalid Badgr issuer URL format.")
        print("Expected format: https://[domain]/public/issuers/[ISSUER_ID]/badges")
        return 1

    print_banner()
    print(f"🎯 Target: {issuer_url}")
    print(f"📁 Output: {output_dir}")
    print(f"🔍 Browser: {'Visible' if show_browser else 'Headless'}")
    print(f"📝 Logging: {'Debug' if log_level == logging.DEBUG else 'Info'}")
    print()

    try:
        # Try to import from the new package structure first
        try:
            from .scraper import scrape_badgr_issuer_complete
        except ImportError:
            # Fallback to legacy import
            repo_root = Path(__file__).resolve().parents[2]
            legacy = repo_root / "badgr_scraper.py"
            if not legacy.exists():
                print("❌ Error: Scraper module not found")
                return 1
            
            import importlib.util
            spec = importlib.util.spec_from_file_location("legacy_badgr_scraper", str(legacy))
            if spec is None or spec.loader is None:
                print("❌ Error: Failed to load legacy scraper module")
                return 1
            
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if not hasattr(module, "scrape_badgr_issuer_complete"):
                print("❌ Error: Legacy scraper is missing 'scrape_badgr_issuer_complete'")
                return 1
            
            scrape_badgr_issuer_complete = module.scrape_badgr_issuer_complete

        # Run the scraper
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
        return 130
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        if log_level == logging.DEBUG:
            import traceback
            traceback.print_exc()
        return 1


def print_banner():
    """Print the application banner."""
    print("=" * 60)
    print("🎖️   BADGR SCRAPER v2.0.0")
    print("=" * 60)
    print("Universal Badgr badge scraper for any issuer")
    print()


def print_usage():
    """Print usage information."""
    print("Usage: badgr-scrapper <issuer_url> [output_directory] [options]")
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
    print("  badgr-scrapper https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges")
    print("  badgr-scrapper https://example.badgr.com/public/issuers/ISSUER_ID/badges ./my_badges")
    print("  badgr-scrapper https://badgr.com/public/issuers/ISSUER_ID/badges --show-browser --verbose")
    print()
    print("For more information, visit: https://github.com/dhruvsuthar1107/badgr-scrapper")


if __name__ == "__main__":
    sys.exit(main())

