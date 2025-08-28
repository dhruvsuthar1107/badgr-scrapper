#!/usr/bin/env python3
"""
Complete Playwright-based Badgr scraper for any issuer
"""

import sys
import os
import json
import asyncio
import logging
from datetime import datetime
from playwright.async_api import async_playwright
import re


def setup_logger(log_level=logging.INFO):
    """Setup logger with console and file output."""
    logger = logging.getLogger('badgr_scraper')
    logger.setLevel(log_level)

    # Clear existing handlers
    logger.handlers.clear()

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_format = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    console_handler.setFormatter(console_format)
    logger.addHandler(console_handler)

    # File handler - create logs directory
    logs_dir = "./logs"
    ensure_directory_exists(logs_dir)
    log_filename = f"badgr_scraper_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    log_filepath = os.path.join(logs_dir, log_filename)
    file_handler = logging.FileHandler(log_filepath)
    file_handler.setLevel(logging.DEBUG)
    file_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    file_handler.setFormatter(file_format)
    logger.addHandler(file_handler)

    return logger


def sanitize_filename(filename):
    """Sanitize filename for filesystem safety."""
    sanitized = re.sub(r'[<>:"|?*\\/]', '_', filename)
    sanitized = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', sanitized)
    sanitized = sanitized.strip(' .')
    if not sanitized:
        sanitized = "unknown"
    if len(sanitized) > 200:
        sanitized = sanitized[:200]
    return sanitized


def ensure_directory_exists(directory_path):
    """Ensure a directory exists."""
    try:
        os.makedirs(directory_path, exist_ok=True)
        return True
    except (OSError, PermissionError):
        return False


async def scrape_badgr_issuer_complete(issuer_url, output_dir="./scraped_badges", show_browser=False, log_level=logging.INFO):
    """
    Complete scraping of any Badgr issuer - extract badge list then scrape each badge.

    Args:
        issuer_url: URL of the issuer page
        output_dir: Directory to save scraped data
        show_browser: Whether to show browser
        log_level: Logging level
    """

    # Setup logger
    logger = setup_logger(log_level)

    print("=" * 60)
    print("BADGR COMPLETE ISSUER SCRAPER")
    print("=" * 60)
    print(f"Issuer URL: {issuer_url}")
    print(f"Output Directory: {output_dir}")
    print(f"Show Browser: {show_browser}")
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    logger.info("=" * 60)
    logger.info("BADGR COMPLETE ISSUER SCRAPER STARTED")
    logger.info("=" * 60)
    logger.info(f"Issuer URL: {issuer_url}")
    logger.info(f"Output Directory: {output_dir}")
    logger.info(f"Show Browser: {show_browser}")
    logger.info(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    async with async_playwright() as p:
        try:
            # Step 1: Launch browser
            print("Step 1: Launching browser...")
            logger.info("Step 1: Launching browser...")

            browser = await p.chromium.launch(
                headless=not show_browser,
                args=['--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu']
            )

            context = await browser.new_context(
                user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                viewport={'width': 1920, 'height': 1080}
            )

            page = await context.new_page()
            print("✅ Browser launched successfully")
            logger.info("✅ Browser launched successfully")

            # Step 2: Try to load existing badge list first, then extract from issuer if needed
            print(f"\nStep 2: Loading badge list...")
            logger.info("Step 2: Loading badge list...")

            badge_list = None
            issuer_name = "Unknown Issuer"

            # First, try to determine issuer name from URL to check for existing directory
            temp_issuer_name = await extract_issuer_name_from_url(issuer_url)
            safe_temp_issuer_name = sanitize_filename(temp_issuer_name)
            potential_issuer_dir = os.path.join(
                output_dir, safe_temp_issuer_name)
            list_filepath = os.path.join(
                potential_issuer_dir, f"{safe_temp_issuer_name}-List_of_badges.json")

            # Try to load existing badge list from issuer-specific directory
            if os.path.exists(list_filepath):
                try:
                    with open(list_filepath, 'r', encoding='utf-8') as f:
                        badge_list = json.load(f)
                    print(
                        f"✅ Loaded existing badge list with {len(badge_list)} badges")
                    logger.info(
                        f"✅ Loaded existing badge list with {len(badge_list)} badges")

                    # If we loaded an existing list, default issuer name from URL-derived hint
                    issuer_name = temp_issuer_name

                except Exception as e:
                    print(f"⚠️  Could not load existing badge list: {str(e)}")
                    logger.warning(
                        f"Could not load existing badge list: {str(e)}")
                    badge_list = None

            # If no existing badge list, extract from issuer page
            if not badge_list:
                print(f"  No existing badge list found, extracting from issuer page...")
                logger.info(
                    "  No existing badge list found, extracting from issuer page...")

                # Try multiple approaches to extract badges
                issuer_name, badge_list = await extract_badge_list(page, issuer_url, logger)

                if not badge_list:
                    print(
                        "⚠️  No badges found with standard selectors, trying alternative methods...")
                    logger.warning(
                        "No badges found with standard selectors, trying alternative methods...")

                    # Try waiting longer and checking again
                    await page.wait_for_timeout(15000)  # Wait 15 more seconds
                    issuer_name, badge_list = await extract_badge_list(page, issuer_url, logger)

                if not badge_list:
                    print("⚠️  Still no badges found after retries.")
                    logger.warning(
                        "Still no badges found after retries.")

                if not badge_list:
                    print("❌ No badges found for this issuer after all attempts")
                    logger.error(
                        "❌ No badges found for this issuer after all attempts")
                    print("💡 This might be due to:")
                    print("   - Page structure changes")
                    print("   - Dynamic content loading issues")
                    print("   - Network connectivity problems")
                    print("   - The issuer page might be empty or private")
                    await browser.close()
                    return 0, 0

                print(
                    f"✅ Extracted {len(badge_list)} badges from issuer: {issuer_name}")
                logger.info(
                    f"✅ Extracted {len(badge_list)} badges from issuer: {issuer_name}")
            else:
                print(f"✅ Using existing badge list for issuer: {issuer_name}")
                logger.info(
                    f"✅ Using existing badge list for issuer: {issuer_name}")

            # Step 3: Create issuer-specific directory and save badge list
            print(f"\nStep 3: Creating issuer directory and saving badge list...")
            logger.info(
                "Step 3: Creating issuer directory and saving badge list...")

            # Create issuer-specific directory (derive fresh name from page when available)
            derived_name = await resolve_issuer_name(page, issuer_url, logger)
            if derived_name and derived_name != "Unknown Issuer":
                issuer_name = derived_name
            safe_issuer_name = sanitize_filename(issuer_name)
            issuer_dir = os.path.join(output_dir, safe_issuer_name)
            ensure_directory_exists(issuer_dir)

            print(f"✅ Created issuer directory: {issuer_dir}")
            logger.info(f"✅ Created issuer directory: {issuer_dir}")

            list_filename = f"{safe_issuer_name}-List_of_badges.json"
            list_filepath = os.path.join(issuer_dir, list_filename)

            with open(list_filepath, 'w', encoding='utf-8') as f:
                json.dump(badge_list, f, indent=2, ensure_ascii=False)

            print(f"✅ Badge list saved: {list_filepath}")
            print(f"  Contains {len(badge_list)} badge entries")
            logger.info(f"✅ Badge list saved: {list_filepath}")
            logger.info(f"  Contains {len(badge_list)} badge entries")

            # Step 4: Scrape each individual badge
            print(f"\nStep 4: Scraping individual badges...")
            logger.info("Step 4: Scraping individual badges...")

            successful_badges = 0
            failed_badges = 0

            # Check for existing files in issuer-specific directory to avoid re-scraping
            safe_issuer_name = sanitize_filename(issuer_name)
            issuer_dir = os.path.join(output_dir, safe_issuer_name)
            ensure_directory_exists(issuer_dir)

            existing_files = {}
            existing_badge_ids = set()

            try:
                for filename in os.listdir(issuer_dir):
                    if filename.endswith('.json') and '_' in filename and not filename.endswith('-List_of_badges.json'):
                        existing_files[filename] = True
                        # Extract badge ID from filename (last part after final underscore)
                        if '_' in filename:
                            badge_id_from_file = filename.rsplit(
                                '_', 1)[1].replace('.json', '')
                            existing_badge_ids.add(badge_id_from_file)
            except Exception as e:
                logger.warning(f"Error reading existing files: {str(e)}")

            print(f"📊 Found {len(existing_files)} existing badge files")
            logger.info(f"📊 Found {len(existing_files)} existing badge files")

            # Compare badge list with existing files to find missing badges
            missing_badges = []
            present_badges = []

            for badge_id, badge_info in badge_list.items():
                badge_name = badge_info["badge_name"]
                safe_badge_name = sanitize_filename(badge_name)
                expected_filename = f"{safe_badge_name}_{badge_id}.json"

                # Check if badge exists by both filename and badge ID
                if expected_filename in existing_files or badge_id in existing_badge_ids:
                    present_badges.append((badge_id, badge_info))
                    logger.debug(
                        f"✅ Found existing badge: {badge_name} ({badge_id})")
                else:
                    missing_badges.append((badge_id, badge_info))
                    logger.debug(f"❌ Missing badge: {badge_name} ({badge_id})")

            # Print detailed comparison
            print(f"📊 Badge Analysis:")
            print(f"  Total badges in list: {len(badge_list)}")
            print(f"  Already scraped: {len(present_badges)}")
            print(f"  Missing/To retry: {len(missing_badges)}")

            logger.info(f"📊 Badge Analysis:")
            logger.info(f"  Total badges in list: {len(badge_list)}")
            logger.info(f"  Already scraped: {len(present_badges)}")
            logger.info(f"  Missing/To retry: {len(missing_badges)}")

            if missing_badges:
                print(f"\n📋 Missing badges to process:")
                logger.info(f"📋 Missing badges to process:")
                # Show first 5
                for i, (badge_id, badge_info) in enumerate(missing_badges[:5], 1):
                    badge_name = badge_info["badge_name"]
                    print(f"  {i}. {badge_name} (ID: {badge_id})")
                    logger.info(f"  {i}. {badge_name} (ID: {badge_id})")
                if len(missing_badges) > 5:
                    print(f"  ... and {len(missing_badges) - 5} more")
                    logger.info(f"  ... and {len(missing_badges) - 5} more")

            # Update badge_list to only include missing badges
            if missing_badges:
                badge_list = {badge_id: badge_info for badge_id,
                              badge_info in missing_badges}
                print(f"\n🔄 Processing only {len(badge_list)} missing badges")
                logger.info(
                    f"🔄 Processing only {len(badge_list)} missing badges")
            else:
                print(f"\n🎉 All badges already scraped! Nothing to do.")
                logger.info(f"🎉 All badges already scraped! Nothing to do.")
                await browser.close()
                return len(present_badges), 0

            for i, (badge_id, badge_info) in enumerate(badge_list.items(), 1):
                try:
                    badge_name = badge_info["badge_name"]
                    badge_url = badge_info["badge_url"]

                    print(
                        f"\nProcessing missing badge {i}/{len(badge_list)}: {badge_name}")
                    logger.info(
                        f"Processing missing badge {i}/{len(badge_list)}: {badge_name}")
                    logger.debug(f"Badge URL: {badge_url}")
                    logger.debug(f"Badge ID: {badge_id}")

                    badge_data = await scrape_single_badge_playwright(page, badge_url, badge_name, logger)

                    if badge_data:
                        # Save badge data into the determined issuer directory
                        await save_badge_data(
                            badge_data,
                            output_dir,
                            badge_url,
                            logger,
                            issuer_dir=issuer_dir,
                            issuer_name=issuer_name,
                        )
                        successful_badges += 1
                        print(
                            f"  ✅ Successfully scraped and saved: {badge_name}")
                        logger.info(
                            f"  ✅ Successfully scraped and saved: {badge_name}")
                    else:
                        failed_badges += 1
                        print(f"  ❌ Failed to scrape: {badge_name}")
                        logger.warning(f"  ❌ Failed to scrape: {badge_name}")

                    # Add delay between requests
                    logger.debug("Adding 2-second delay between requests...")
                    await page.wait_for_timeout(2000)

                except Exception as e:
                    badge_name = badge_info.get("badge_name", "Unknown Badge")
                    print(f"  ❌ Error processing {badge_name}: {str(e)}")
                    logger.error(
                        f"  ❌ Error processing {badge_name}: {str(e)}")
                    failed_badges += 1
                    continue

            # Step 5: Summary
            total_existing = len(
                present_badges) if 'present_badges' in locals() else 0
            # Original badge list size
            total_in_list = len(badge_list) + total_existing
            total_successful = total_existing + successful_badges

            print(f"\n" + "=" * 60)
            print("COMPLETE ISSUER SCRAPING FINISHED")
            print("=" * 60)
            print(f"Issuer: {issuer_name}")
            print(f"Total badges in list: {total_in_list}")
            print(f"Previously scraped: {total_existing}")
            print(f"Newly scraped: {successful_badges}")
            print(f"Still failed: {failed_badges}")
            print(f"Total successful: {total_successful}/{total_in_list}")
            print(
                f"Overall success rate: {(total_successful/total_in_list*100):.1f}%")
            print(f"Badge list saved: {list_filename}")
            print(f"Output directory: {output_dir}")
            print(f"End time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

            logger.info(
                f"Scraping completed: {successful_badges} newly scraped, {failed_badges} still failed, {total_successful} total successful")

            await browser.close()
            return successful_badges, failed_badges

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            logger.error(f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
            return 0, 0


async def extract_badge_list(page, issuer_url, logger=None):
    """
    Extract list of all badges from issuer page.

    Args:
        page: Playwright page object
        issuer_url: URL of the issuer page
        logger: Logger instance

    Returns:
        Tuple of (issuer_name, badge_dict)
    """

    try:
        # Navigate to issuer page with retry logic
        max_retries = 3
        for attempt in range(max_retries):
            try:
                if logger:
                    logger.debug(
                        f"  Attempt {attempt + 1}/{max_retries} to load issuer page")

                # Use networkidle to wait for dynamic content
                await page.goto(issuer_url, wait_until='networkidle', timeout=60000)
                # Wait longer for dynamic content
                await page.wait_for_timeout(10000)
                break
            except Exception as e:
                if attempt < max_retries - 1:
                    if logger:
                        logger.warning(
                            f"  Attempt {attempt + 1} failed, retrying: {str(e)}")
                    await page.wait_for_timeout(5000)  # Wait before retry
                    continue
                else:
                    raise e

        page_title = await page.title()
        print(f"  Loaded issuer page: {page_title}")
        if logger:
            logger.info(f"  Loaded issuer page: {page_title}")

        # Extract issuer name (robust multi-strategy)
        issuer_name = await resolve_issuer_name(page, issuer_url, logger)
        print(f"  Issuer name: {issuer_name}")
        if logger:
            logger.info(f"  Issuer name: {issuer_name}")

        # Look for badge links
        badge_dict = {}

        # Try multiple strategies to find badge links
        badge_link_selectors = [
            'a[href*="/public/badges/"]',
            'a[href*="/badges/"]',
            'a[href*="badge"]',
            'a:has-text("Certificate")',
            'a:has-text("Competency")',
            'a:has-text("Specialization")',
            'a[title*="badge"]',
            'a[title*="certificate"]',
            'a[class*="badge"]',
            'a[class*="card"]',
            '.badge-card a',
            '.card a',
            '[data-badge] a'
        ]

        for selector in badge_link_selectors:
            try:
                print(f"    Trying selector: {selector}")
                if logger:
                    logger.debug(f"    Trying selector: {selector}")

                # Find all matching links
                links = await page.locator(selector).all()

                for link in links:
                    try:
                        href = await link.get_attribute('href')
                        text = await link.text_content()

                        if href and '/badges/' in href:
                            # Make URL absolute
                            if href.startswith('/'):
                                # Extract domain from issuer_url
                                domain_match = re.search(
                                    r'https?://([^/]+)', issuer_url)
                                if domain_match:
                                    full_url = f"https://{domain_match.group(1)}{href}"
                                else:
                                    full_url = f"https://badgr.com{href}"
                            elif not href.startswith('http'):
                                domain_match = re.search(
                                    r'https?://([^/]+)', issuer_url)
                                if domain_match:
                                    full_url = f"https://{domain_match.group(1)}/{href}"
                                else:
                                    full_url = f"https://badgr.com/{href}"
                            else:
                                full_url = href

                            # Use text as badge name, fallback to URL
                            badge_name = text.strip() if text and text.strip(
                            ) else f"Badge_{href.split('/')[-1]}"

                            # Extract badge ID from URL
                            badge_id = full_url.split(
                                '/')[-1] if full_url else f"badge_{len(badge_dict)+1}"

                            # Clean badge name
                            if len(badge_name) > 3 and badge_id not in badge_dict:
                                badge_dict[badge_id] = {
                                    "badge_name": badge_name,
                                    "badge_url": full_url
                                }
                                print(f"    Found badge: {badge_name}")
                                if logger:
                                    logger.debug(
                                        f"    Found badge: {badge_name} (ID: {badge_id})")

                    except Exception as link_error:
                        if logger:
                            logger.debug(
                                f"    Error processing link: {str(link_error)}")
                        continue

                if badge_dict:
                    print(
                        f"  ✅ Found {len(badge_dict)} badges using selector: {selector}")
                    if logger:
                        logger.info(
                            f"  ✅ Found {len(badge_dict)} badges using selector: {selector}")
                    break

            except Exception as selector_error:
                if logger:
                    logger.debug(f"    Selector failed: {str(selector_error)}")
                continue

        # If no badges found with selectors, try to find them in page content
        if not badge_dict:
            print("  Trying to extract badges from page content...")
            badge_dict = await extract_badges_from_content(page, issuer_url)

        # Debug: If still no badges found, let's see what links are on the page
        if not badge_dict:
            print("  🔍 Debug: Checking all links on the page...")
            if logger:
                logger.debug("🔍 Debug: Checking all links on the page...")

            all_links = await page.locator('a').all()
            print(f"  Found {len(all_links)} total links on the page")

            # Show first 10 links for debugging
            for i, link in enumerate(all_links[:10]):
                try:
                    href = await link.get_attribute('href')
                    text = await link.text_content()
                    print(f"    Link {i+1}: {text[:50]}... -> {href}")
                    if logger:
                        logger.debug(
                            f"    Link {i+1}: {text[:50]}... -> {href}")
                except:
                    continue

        return issuer_name, badge_dict

    except Exception as e:
        print(f"  ❌ Error extracting badge list: {str(e)}")
        return "Unknown Issuer", {}


async def extract_issuer_name_from_url(issuer_url):
    """Extract issuer name from URL without needing page content."""

    # Extract issuer ID from URL first (most reliable)
    issuer_id_match = re.search(r'/issuers/([^/]+)', issuer_url)
    if issuer_id_match:
        issuer_id = issuer_id_match.group(1)
        return f"Issuer_{issuer_id[:12]}"

    # Extract domain-based issuer name for badgr.com subdomains
    if '.badgr.com' in issuer_url.lower():
        domain_match = re.search(
            r'https?://([^.]+)\.badgr\.com', issuer_url.lower())
        if domain_match:
            subdomain = domain_match.group(1)
            return f"{subdomain.title()}_Badges"
        else:
            return "Badgr_Issuer"

    # Extract from general domain
    domain_match = re.search(r'https?://([^/]+)', issuer_url)
    if domain_match:
        domain = domain_match.group(1).replace('.', '_')
        return f"{domain}_Issuer"

    return "Unknown_Issuer"


async def extract_issuer_name(page, issuer_url, logger=None):
    """Extract issuer name from page."""

    try:
        # Try page title first
        page_title = await page.title()
        if page_title and "Digital Credential Network" not in page_title:
            if " - " in page_title:
                return page_title.split(" - ")[0].strip()
            return page_title.strip()

        # Try to find issuer name in page content
        issuer_selectors = [
            'h1',
            '.issuer-name',
            '.organization-name',
            'h2'
        ]

        for selector in issuer_selectors:
            try:
                element = page.locator(selector).first
                if await element.count() > 0:
                    text = await element.text_content()
                    if text and len(text.strip()) > 3 and "Digital Credential Network" not in text:
                        return text.strip()
            except:
                continue

        # Extract from URL - make it generic for any domain
        url_lower = issuer_url.lower()
        if '.badgr.com' in url_lower:
            # Extract domain-based issuer name
            domain_match = re.search(
                r'https?://([^.]+)\.badgr\.com', url_lower)
            if domain_match:
                return f"{domain_match.group(1).title()} Badges"
            else:
                return "Badgr Issuer"

        # Extract issuer ID from URL
        issuer_id_match = re.search(r'/issuers/([^/]+)', issuer_url)
        if issuer_id_match:
            issuer_id = issuer_id_match.group(1)
            return f"Issuer_{issuer_id[:8]}"

        return "Unknown Issuer"

    except Exception as e:
        if logger:
            logger.debug(f"    Error extracting issuer name: {str(e)}")
        return "Unknown Issuer"


async def resolve_issuer_name(page, issuer_url, logger=None):
    """Resolve issuer name using DOM, meta tags, title heuristics, API fallback, then URL."""

    # 1) DOM selectors
    try:
        selector_candidates = [
            '.issuer-name', '[data-testid="issuer-name"]', '.organization-name',
            'header h1', 'main h1', 'h1', 'h2'
        ]
        for selector in selector_candidates:
            try:
                element = page.locator(selector).first
                if await element.count() > 0:
                    text = await element.text_content()
                    if text and len(text.strip()) > 3 and 'Digital Credential Network' not in text:
                        return text.strip()
            except Exception:
                continue
    except Exception:
        pass

    # 2) Meta/OG tags and title heuristics
    try:
        content = await page.content()
        # Try OG/twitter title
        og_title_match = re.search(r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)["\']', content, re.IGNORECASE)
        tw_title_match = re.search(r'<meta[^>]+name=["\']twitter:title["\'][^>]+content=["\']([^"\']+)["\']', content, re.IGNORECASE)
        page_title = await page.title()
        candidate_titles = [t for t in [og_title_match.group(1) if og_title_match else None,
                                        tw_title_match.group(1) if tw_title_match else None,
                                        page_title] if t]
        for title in candidate_titles:
            # If title contains " - " or " | ", prefer the non-generic segment
            for sep in [" - ", " | "]:
                if sep in title:
                    parts = [p.strip() for p in title.split(sep) if p.strip()]
                    # Drop generic words like 'Badges'/'Badging'
                    filtered = [p for p in parts if p.lower() not in ["badges", "badging"]]
                    if filtered:
                        return filtered[-1]
            if title and title.lower() not in ["badges", "badging"]:
                return title.strip()
    except Exception:
        pass

    # 3) Public API by issuer_id
    try:
        issuer_id_match = re.search(r'/issuers/([^/]+)', issuer_url)
        host_match = re.search(r'https?://([^/]+)', issuer_url)
        if issuer_id_match and host_match:
            issuer_id = issuer_id_match.group(1)
            host = host_match.group(1)
            api_urls = []
            if 'badgr.com' in host:
                api_urls.append(f'https://api.badgr.io/public/issuers/{issuer_id}')
            api_urls.append(f'https://{host}/api/public/issuers/{issuer_id}')

            for api_url in api_urls:
                try:
                    # Fetch via page.goto to avoid adding requests deps
                    await page.goto(api_url, wait_until='domcontentloaded', timeout=15000)
                    body_text = await page.text_content('body')
                    if body_text and body_text.strip().startswith('{'):
                        data = json.loads(body_text.strip())
                        name = data.get('name') or data.get('issuer', {}).get('name')
                        if name and name.strip():
                            return name.strip()
                except Exception:
                    continue
    except Exception:
        pass

    # 4) Subdomain fallback
    try:
        domain_match = re.search(r'https?://([^.]+)\.badgr\.com', issuer_url.lower())
        if domain_match:
            return f"{domain_match.group(1).title()} Badges"
    except Exception:
        pass

    # 5) Stable ID fallback
    try:
        issuer_id_match = re.search(r'/issuers/([^/]+)', issuer_url)
        if issuer_id_match:
            return f"Issuer_{issuer_id_match.group(1)[:8]}"
    except Exception:
        pass

    return "Unknown Issuer"

async def extract_badges_from_content(page, issuer_url):
    """Extract badges from page content when selectors don't work."""

    badge_dict = {}

    try:
        # Get all page content
        page_content = await page.content()

        # Look for badge URLs in the HTML - make it generic for any domain
        domain_match = re.search(r'https?://([^/]+)', issuer_url)
        if domain_match:
            domain = domain_match.group(1)
            badge_url_pattern = rf'https?://{re.escape(domain)}/[^"\s]*?/badges/[^"\s]+'
        else:
            badge_url_pattern = r'https?://[^"\s]*?/badges/[^"\s]+'

        badge_urls = re.findall(badge_url_pattern, page_content)

        for i, url in enumerate(set(badge_urls), 1):  # Remove duplicates
            badge_id = url.split('/')[-1] if url else f"badge_{i}"
            badge_name = f"Badge_{i}"
            badge_dict[badge_id] = {
                "badge_name": badge_name,
                "badge_url": url
            }

        if badge_dict:
            print(f"    Found {len(badge_dict)} badges from content analysis")

    except Exception as e:
        print(f"    Error extracting from content: {str(e)}")

    return badge_dict


async def scrape_single_badge_playwright(page, badge_url, badge_name, logger=None):
    """
    Scrape a single badge using Playwright.

    Args:
        page: Playwright page object
        badge_url: URL of the badge
        badge_name: Name of the badge
        logger: Logger instance

    Returns:
        Badge data dictionary or None
    """

    try:
        print(f"    Loading badge page: {badge_url}")
        if logger:
            logger.debug(f"    Loading badge page: {badge_url}")

        # Navigate to badge page with retry logic
        max_retries = 3
        for attempt in range(max_retries):
            try:
                if logger:
                    logger.debug(
                        f"    Attempt {attempt + 1}/{max_retries} to load badge page")

                # Use domcontentloaded for faster loading
                await page.goto(badge_url, wait_until='domcontentloaded', timeout=45000)
                await page.wait_for_timeout(3000)  # Reduced wait time
                break
            except Exception as e:
                if attempt < max_retries - 1:
                    if logger:
                        logger.warning(
                            f"    Attempt {attempt + 1} failed, retrying: {str(e)}")
                    await page.wait_for_timeout(5000)  # Wait before retry
                    continue
                else:
                    raise e

        # Try to find and click "View JSON" button
        json_data = None

        json_button_selectors = [
            'button:has-text("View JSON")',
            'a:has-text("View JSON")',
            'button:has-text("JSON")',
            '*:has-text("View JSON")'
        ]

        for selector in json_button_selectors:
            try:
                await page.wait_for_selector(selector, timeout=5000)
                await page.locator(selector).scroll_into_view_if_needed()
                await page.wait_for_timeout(1000)
                await page.locator(selector).click()

                print(f"    ✅ Clicked JSON button")
                if logger:
                    logger.debug(f"    ✅ Clicked JSON button")

                # Wait for modal and extract JSON
                await page.wait_for_timeout(3000)

                modal_selectors = [
                    'div[role="dialog"] pre',
                    'div[role="dialog"] code',
                    '.modal pre',
                    '.modal code',
                    'pre:has-text("{")',
                    'code:has-text("{")'
                ]

                for modal_selector in modal_selectors:
                    try:
                        json_element = page.locator(modal_selector).first
                        if await json_element.count() > 0:
                            json_text = await json_element.text_content()
                            if json_text and json_text.strip().startswith('{'):
                                json_data = json.loads(json_text.strip())
                                print(f"    ✅ Extracted JSON from modal")
                                if logger:
                                    logger.debug(
                                        f"    ✅ Extracted JSON from modal")
                                break
                    except:
                        continue

                if json_data:
                    break

            except:
                continue

        # If modal method failed, try direct API access
        if not json_data:
            print(f"    Trying direct API access...")
            if logger:
                logger.debug(f"    Trying direct API access...")
            json_data = await try_direct_api_access(page, badge_url, logger)

        if json_data:
            print(f"    ✅ Badge data extracted successfully")
            if logger:
                logger.info(
                    f"    ✅ Badge data extracted successfully for: {badge_name}")
            return json_data
        else:
            print(f"    ❌ Could not extract badge data")
            if logger:
                logger.warning(
                    f"    ❌ Could not extract badge data for: {badge_name}")
            return None

    except Exception as e:
        print(f"    ❌ Error scraping badge: {str(e)}")
        if logger:
            logger.error(f"    ❌ Error scraping badge {badge_name}: {str(e)}")
        return None


async def try_direct_api_access(page, badge_url, logger=None):
    """Try direct API access for badge JSON with retry logic."""

    badge_id = badge_url.split('/')[-1]

    # Extract domain from badge_url to construct API URL
    domain_match = re.search(r'https?://([^/]+)', badge_url)
    if domain_match and 'badgr.com' in domain_match.group(1):
        # For badgr.com domains, use api.badgr.io
        api_url = f"https://api.badgr.io/public/badges/{badge_id}"
    else:
        # For other domains, try to construct API URL
        api_url = badge_url.replace('/public/badges/', '/api/public/badges/')

    max_retries = 3
    for attempt in range(max_retries):
        try:
            if logger:
                logger.debug(
                    f"      API attempt {attempt + 1}/{max_retries}: {api_url}")

            await page.goto(api_url, wait_until='domcontentloaded', timeout=30000)
            await page.wait_for_timeout(2000)

            # Try to extract JSON from pre tag or body
            pre_element = page.locator('pre').first
            if await pre_element.count() > 0:
                json_text = await pre_element.text_content()
                if json_text and json_text.strip().startswith('{'):
                    if logger:
                        logger.debug(
                            f"      ✅ API access successful on attempt {attempt + 1}")
                    return json.loads(json_text.strip())

            # Try body text
            body_text = await page.text_content('body')
            if body_text and body_text.strip().startswith('{'):
                if logger:
                    logger.debug(
                        f"      ✅ API access successful on attempt {attempt + 1}")
                return json.loads(body_text.strip())

        except Exception as e:
            if attempt < max_retries - 1:
                if logger:
                    logger.warning(
                        f"      API attempt {attempt + 1} failed, retrying: {str(e)}")
                await page.wait_for_timeout(3000)  # Wait before retry
                continue
            else:
                print(
                    f"      API access failed after {max_retries} attempts: {str(e)}")
                if logger:
                    logger.error(
                        f"      API access failed after {max_retries} attempts: {str(e)}")

    return None


async def try_wgu_fallback_discovery(page, logger=None):
    """Deprecated WGU-specific fallback: retained for compatibility, returns empty for generalization."""
    if logger:
        logger.debug("WGU-specific fallback disabled in generalized scraper.")
    return {}


async def save_badge_data(badge_data, output_dir, badge_url=None, logger=None, issuer_dir=None, issuer_name=None):
    """
    Save badge data as single JSON file.

    Args:
        badge_data: Badge data dictionary
        output_dir: Output directory
        badge_url: Badge URL for extracting badge ID
        logger: Logger instance
    """

    try:
        badge_name = badge_data.get('name', 'Unknown Badge')
        safe_badge_name = sanitize_filename(badge_name)

        # Determine issuer directory/name
        if issuer_dir is None:
            # Prefer provided issuer_name; else derive from badge_data or URL
            if issuer_name is None:
                derived_issuer_name = badge_data.get('issuer', {}).get('name') or "Unknown Issuer"
                if (not derived_issuer_name or derived_issuer_name == 'Unknown Issuer') and badge_url:
                    # Try subdomain-based generic fallback
                    domain_match = re.search(r'https?://([^.]+)\.badgr\.com', badge_url.lower())
                    if domain_match:
                        derived_issuer_name = f"{domain_match.group(1).title()} Badges"
                issuer_name = derived_issuer_name
            safe_issuer_name = sanitize_filename(issuer_name)
            issuer_dir = os.path.join(output_dir, safe_issuer_name)
        ensure_directory_exists(issuer_dir)

        # Extract badge ID from URL or JSON
        badge_id = 'unknown'
        if badge_url:
            badge_id = badge_url.split('/')[-1]
        elif badge_data.get('id'):
            # Try to extract ID from the JSON id field
            json_id = badge_data.get('id', '')
            if '/badges/' in json_id:
                badge_id = json_id.split('/badges/')[-1]

        # Save in issuer directory as BadgeName_BadgeID.json
        filename = f"{safe_badge_name}_{badge_id}.json"
        filepath = os.path.join(issuer_dir, filename)

        # Add metadata
        final_data = {
            **badge_data,
            "_metadata": {
                "scraper_version": "2.0.0",
                "scraper_type": "playwright",
                "extracted_at": datetime.now().isoformat(),
                "source_url": badge_data.get('id', '')
            }
        }

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(final_data, f, indent=2, ensure_ascii=False)

        print(f"    💾 Saved: {filepath}")
        if logger:
            logger.info(f"    💾 Saved: {filepath}")

    except Exception as e:
        print(f"    ❌ Error saving badge: {str(e)}")
        if logger:
            logger.error(f"    ❌ Error saving badge: {str(e)}")


def main():
    """Main function."""

    if len(sys.argv) < 2:
        print(
            "Usage: python badgr_scraper.py <issuer_url> [output_directory] [--show-browser] [--verbose]")
        print("\nExample:")
        print("  python badgr_scraper.py https://wgu.badgr.com/public/issuers/UP3FmZ9nS0amwFynM_5yUA/badges")
        print("  python badgr_scraper.py https://example.badgr.com/public/issuers/ISSUER_ID/badges ./badges --show-browser")
        print("  python badgr_scraper.py https://badgr.com/public/issuers/ISSUER_ID/badges ./badges --verbose")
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

    # Run the async scraper
    successful, failed = asyncio.run(
        scrape_badgr_issuer_complete(issuer_url, output_dir, show_browser, log_level))

    if successful > 0:
        print(
            f"\n🎉 Scraping completed! {successful} badges scraped successfully")
    else:
        print(f"\n❌ Scraping failed - no badges were scraped")


if __name__ == '__main__':
    main()
