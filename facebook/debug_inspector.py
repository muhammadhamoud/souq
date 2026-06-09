"""
debug_inspector.py
==================
Run this FIRST to inspect what Facebook's DOM actually looks like in your
browser. It will print the selectors that are present so we can update
post_extractor.py accordingly.

Usage:
    python debug_inspector.py
"""

import asyncio
from playwright.async_api import async_playwright

CDP_URL = "http://localhost:9222"

async def main():
    async with async_playwright() as p:
        print(f"[*] Connecting to Chrome at {CDP_URL} ...")
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        pages   = context.pages
        page    = next((pg for pg in pages if "facebook.com" in pg.url), pages[0])
        print(f"[*] Attached to: {page.url}\n")

        report = await page.evaluate("""
        () => {
            const r = {};

            const selectors = [
                '[role="article"]',
                '[data-pagelet*="FeedUnit"]',
                '[data-pagelet*="Story"]',
                '[data-testid*="story"]',
                '[data-testid*="post"]',
                '[data-testid="Keycommand_wrapper"]',
                'div[class*="userContent"]',
                'div[class*="story"]',
                'div[class*="feed"]',
                'div[data-gt]',
                'div[id*="hyperfeed_story"]',
                // Try to find any container that holds author + text + like button together
                'div:has(a[href*="/posts/"]):has(button[aria-label*="Like"])',
                'div:has(a[href*="story_fbid"]):has(span)',
            ];

            for (const sel of selectors) {
                try {
                    const els = document.querySelectorAll(sel);
                    r[sel] = els.length;
                } catch(e) {
                    r[sel] = `ERROR: ${e.message}`;
                }
            }

            // Also dump the first 5 unique top-level attributes we see on potential post containers
            const divsWithGt = Array.from(document.querySelectorAll('div[data-gt]')).slice(0, 3);
            r['__sample_data_gt'] = divsWithGt.map(d => d.getAttribute('data-gt')?.slice(0, 120));

            // Pagelet names
            const pagelets = Array.from(document.querySelectorAll('[data-pagelet]'))
                .map(el => el.getAttribute('data-pagelet'))
                .filter((v, i, a) => a.indexOf(v) === i)
                .slice(0, 30);
            r['__pagelets'] = pagelets;

            // Check what's actually in the feed area
            const feedArea = document.querySelector('[role="main"]') || document.body;
            const topDivs = Array.from(feedArea.children).slice(0, 5).map(el => ({
                tag: el.tagName,
                id: el.id,
                role: el.getAttribute('role'),
                dataPagelet: el.getAttribute('data-pagelet'),
                classSnippet: (el.className || '').slice(0, 80),
                childCount: el.children.length,
            }));
            r['__feed_top_divs'] = topDivs;

            // Find all hrefs containing /posts/ or story_fbid
            const postLinks = Array.from(document.querySelectorAll('a[href*="/posts/"], a[href*="story_fbid"]'))
                .slice(0, 5)
                .map(a => ({
                    href: a.href.slice(0, 120),
                    parentTag: a.parentElement?.tagName,
                    grandParentRole: a.parentElement?.parentElement?.getAttribute('role'),
                    closestArticle: !!a.closest('[role="article"]'),
                    depth: (function(el, d=0){ while(el.parentElement && d<20){el=el.parentElement;d++;} return d; })(a),
                }));
            r['__post_links'] = postLinks;

            return r;
        }
        """)

        import json
        print("=== DOM INSPECTION REPORT ===\n")
        print(json.dumps(report, indent=2))
        print("\n[*] Share this output so we can fix the selectors.")

asyncio.run(main())
