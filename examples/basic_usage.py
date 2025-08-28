#!/usr/bin/env python3
"""
Basic usage example for the Badgr Scraper.

This script demonstrates how to use the scraper programmatically.
"""

import asyncio
import sys
import os

# Add the parent directory to the path so we can import the scraper
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

async def main():
    """Example of using the scraper programmatically."""
    
    # Example issuer URL (WGU Academic Credentials)
    issuer_url = "https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges"
    output_dir = "./example_output"
    
    print("🎖️  Badgr Scraper - Basic Usage Example")
    print("=" * 50)
    print(f"Target URL: {issuer_url}")
    print(f"Output Directory: {output_dir}")
    print()
    
    try:
        # Import the scraper function
        try:
            from src.badgr_scraper.scraper import scrape_badgr_issuer_complete
        except ImportError:
            # Fallback to legacy import
            from badgr_scraper import scrape_badgr_issuer_complete
        
        print("🚀 Starting scraper...")
        
        # Run the scraper
        successful, failed = await scrape_badgr_issuer_complete(
            issuer_url=issuer_url,
            output_dir=output_dir,
            show_browser=False,  # Set to True to see the browser
            log_level=1  # INFO level
        )
        
        print("\n📊 Results:")
        print(f"✅ Successfully scraped: {successful} badges")
        print(f"❌ Failed to scrape: {failed} badges")
        
        if successful > 0:
            print(f"\n🎉 Scraping completed! Check the '{output_dir}' directory for results.")
        else:
            print("\n⚠️  No badges were scraped. Check the logs for details.")
            
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure you have installed the scraper and its dependencies.")
        print("Run: pip install -r requirements.txt")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Check the logs for more details.")

if __name__ == "__main__":
    # Run the async function
    asyncio.run(main())
