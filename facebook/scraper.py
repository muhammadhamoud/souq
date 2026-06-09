r"""
Facebook Feed Scraper - Main Orchestrator
==========================================
Connects to your already-running Chrome browser (with your FB session)
and scrapes the newsfeed: posts, images, and video screenshots.

Usage:
  1. Launch Chrome with remote debugging:
       Windows : chrome.exe --remote-debugging-port=9222 --user-data-dir="C:/tmp/chrome_dev"
       macOS   : open -a "Google Chrome" --args --remote-debugging-port=9222 --user-data-dir=/tmp/chrome_dev
       Linux   : google-chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome_dev
  2. Navigate to https://www.facebook.com in that browser and log in.
  3. Run this script: python scraper.py
"""

import asyncio
import argparse
import sys
sys.stdout.reconfigure(encoding="utf-8")
from playwright.async_api import async_playwright

from post_extractor import PostExtractor
from media_downloader import MediaDownloader
from storage import Storage

# ── Configuration ─────────────────────────────────────────────────────────────
CDP_URL        = "http://localhost:9222"   # Chrome DevTools Protocol endpoint
OUTPUT_DIR     = "output"                  # Root folder for all scraped data
TARGET_POSTS   = 400                        # How many posts to collect before stopping
SCROLL_PAUSE   = 3.5                       # Seconds to wait after each scroll
MAX_SCROLLS    = 600                       # Safety cap to prevent infinite scroll
# ──────────────────────────────────────────────────────────────────────────────


async def main(target_posts: int = TARGET_POSTS):
    print("=" * 60)
    print("  Facebook Feed Scraper")
    print("=" * 60)

    storage    = Storage(OUTPUT_DIR)
    downloader = MediaDownloader(OUTPUT_DIR)

    async with async_playwright() as p:
        # ── Connect to your running Chrome ────────────────────────────────
        print(f"\n[*] Connecting to Chrome at {CDP_URL} ...")
        try:
            browser = await p.chromium.connect_over_cdp(CDP_URL)
        except Exception as e:
            print(f"\n[ERROR] Could not connect to Chrome: {e}")
            print("        Make sure Chrome is running with --remote-debugging-port=9222")
            return

        # Use the first available page (your open Facebook tab)
        context = browser.contexts[0]
        pages   = context.pages
        page    = next((pg for pg in pages if "facebook.com" in pg.url), pages[0])

        print(f"[*] Attached to page: {page.url}")
        print(f"[*] Target: collect {target_posts} posts\n")

        extractor   = PostExtractor(page)
        seen_ids    = set()
        posts_saved = 0
        scroll_count = 0

        # ── Wait for real posts to render ─────────────────────────────────
        print("[*] Waiting for feed to load...")
        try:
            await page.wait_for_function(
                """() => {
                    return Array.from(document.querySelectorAll('[aria-label]')).some(
                        el => /^(Actions for this post|Hide post) by /i.test(el.getAttribute('aria-label') || '')
                    );
                }""",
                timeout=20000,
            )
            print("[*] Feed loaded — starting extraction\n")
        except Exception:
            print("[!] Timed out waiting for feed; attempting extraction anyway\n")

        # ── Main scrape loop ───────────────────────────────────────────────
        while posts_saved < target_posts and scroll_count < MAX_SCROLLS:

            print(f"[Scroll {scroll_count + 1}] Expanding truncated posts...")
            expanded = await extractor.expand_see_more()
            if expanded:
                print(f"           Clicked {expanded} 'See more' button(s)")
            raw_posts = await extractor.extract_visible_posts()
            print(f"           Found {len(raw_posts)} candidate containers")

            for raw in raw_posts:
                post_id = raw.get("post_id")
                if not post_id or post_id in seen_ids:
                    continue

                # ── Group filter: only keep real-estate / cars posts ───────
                group_name = raw.get("group_name") or ""
                if not any(kw in group_name for kw in ["عقار", "سيارات"]):
                    seen_ids.add(post_id)   # mark seen so we don't re-check
                    continue

                seen_ids.add(post_id)

                # Download images using Playwright (carries session cookies)
                image_paths = []
                for idx, img_url in enumerate(raw.get("images", [])):
                    path = await downloader.download_image(page, img_url, post_id, idx)
                    if path:
                        image_paths.append(path)

                # Screenshot videos
                video_paths = []
                if raw.get("has_video"):
                    path = await downloader.screenshot_video(page, None, post_id, 0)
                    if path:
                        video_paths.append(path)

                # Build final post record
                post_record = {
                    "post_id"          : post_id,
                    "group_name"       : group_name,
                    "author_name"      : raw.get("author_name"),
                    "author_url"       : raw.get("author_url"),
                    "timestamp"        : raw.get("timestamp"),
                    "content"          : raw.get("content"),
                    "post_url"         : raw.get("post_url"),
                    "reactions"        : raw.get("reactions"),
                    "comments"         : raw.get("comments"),
                    "shares"           : raw.get("shares"),
                    "images"           : image_paths,
                    "video_screenshots": video_paths,
                    "scraped_at"       : raw.get("scraped_at"),
                }

                storage.save_post(post_record)
                posts_saved += 1

                print(
                    f"  [+] Post {posts_saved:>3}/{target_posts} saved | "
                    f"id={str(post_id)[:14]}... | "
                    f"group={group_name[:20]} | "
                    f"imgs={len(image_paths)} vids={len(video_paths)}"
                )

                if posts_saved >= target_posts:
                    break

            # Scroll down for more posts
            await page.evaluate("window.scrollBy(0, window.innerHeight * 2)")
            await asyncio.sleep(SCROLL_PAUSE)
            scroll_count += 1

        # ── Done ──────────────────────────────────────────────────────────
        print(f"\n[✓] Scraping complete — {posts_saved} posts saved to '{OUTPUT_DIR}/'")
        storage.write_index()
        print(f"[✓] Master index written to '{OUTPUT_DIR}/index.json'")

        print(f"[i] Run  python extract_to_excel.py  to generate the Excel workbook.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Facebook Feed Scraper")
    parser.add_argument(
        "--posts", type=int, default=TARGET_POSTS,
        help=f"Number of posts to collect (default: {TARGET_POSTS})"
    )
    args = parser.parse_args()
    asyncio.run(main(target_posts=args.posts))
