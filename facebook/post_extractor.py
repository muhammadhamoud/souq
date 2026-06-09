"""
post_extractor.py  (v3 — aria-label heuristic, no stable selectors)
=====================================================================
Facebook's current DOM (2025+) has:
  - No [role="article"] with real content — those are empty loading placeholders
  - No /posts/, story_fbid, pfbid links in the feed
  - No data-pagelet, data-ft, or any stable attributes on post divs

The only reliable anchors are aria-labels on interactive buttons:
  "Actions for this post by <name>" — exactly one per post, always present
  "Like <name>'s post", "Comment on <name>'s post"

Strategy:
  1. Find all "Actions for this post" buttons (one per post)
  2. Walk up the DOM to find the smallest ancestor that also contains
     a Like AND a Comment button AND has substantial text
  3. Extract post data from that container
"""

import re
from playwright.async_api import Page


class PostExtractor:

    def __init__(self, page: Page):
        self.page = page

    async def expand_see_more(self) -> int:
        """
        Click every visible "See more" / "See More" / "أكمل القراءة" button
        in the feed, then wait for the DOM to settle.
        Returns the number of buttons clicked.
        """
        import asyncio

        # Collect all candidate "See more" buttons
        buttons = await self.page.query_selector_all(
            '[role="button"], div[tabindex="0"], span[role="button"]'
        )

        clicked = 0
        for btn in buttons:
            try:
                text = (await btn.inner_text()).strip()
                if text.lower() in ("see more", "see less expanded", "أكمل القراءة", "المزيد"):
                    await btn.click(timeout=2000)
                    clicked += 1
            except Exception:
                pass

        if clicked:
            await asyncio.sleep(0.8)   # let expanded content render

        return clicked

    async def extract_visible_posts(self) -> list[dict]:
        return await self.page.evaluate("""
        () => {
            // ── Find post containers via aria-label heuristic ─────────────
            const containers = findPostContainers();

            // ── Extract data from each container ──────────────────────────
            const results = [];
            const seenIds = new Set();

            for (const el of containers) {
                try {
                    const post = extractPost(el);
                    if (post && post.post_id && !seenIds.has(post.post_id)) {
                        seenIds.add(post.post_id);
                        results.push(post);
                    }
                } catch(e) { /* skip broken containers */ }
            }

            return results;

            // ══════════════════════════════════════════════════════════════
            // CONTAINER FINDER
            // ══════════════════════════════════════════════════════════════

            function findPostContainers() {
                // "Actions for this post by X" — exactly one per post
                let anchors = Array.from(document.querySelectorAll('[aria-label]')).filter(el => {
                    const l = el.getAttribute('aria-label') || '';
                    return /^(Actions for this post|Hide post) by /i.test(l);
                });

                // Fallback: use "Like X's post" buttons as anchors
                if (anchors.length === 0) {
                    anchors = Array.from(document.querySelectorAll('[aria-label]')).filter(el => {
                        const l = el.getAttribute('aria-label') || '';
                        return /Like .+?'s post/i.test(l);
                    });
                }

                const containers = [];
                const seen = new WeakSet();

                for (const anchor of anchors) {
                    let el = anchor.parentElement;
                    let depth = 0;
                    let found = null;

                    while (el && depth < 30) {
                        const textLen = (el.innerText || '').trim().length;
                        const hasLike = el.querySelector(
                            '[aria-label*="Like"][aria-label*="post"],' +
                            '[aria-label*="React"][aria-label*="post"],' +
                            '[aria-label*="أعجبني"]'
                        );
                        const hasComment = el.querySelector(
                            '[aria-label*="Comment on"],' +
                            '[aria-label*="تعليق"]'
                        );
                        // Stop if this element wraps more than one post
                        const actionsBtnCount = el.querySelectorAll(
                            '[aria-label^="Actions for this post"]'
                        ).length;

                        if (hasLike && hasComment && textLen > 150 && textLen < 6000
                            && actionsBtnCount <= 1) {
                            found = el;
                            break;
                        }
                        el = el.parentElement;
                        depth++;
                    }

                    if (found && !seen.has(found)) {
                        seen.add(found);
                        containers.push(found);
                    }
                }

                return containers;
            }

            // ══════════════════════════════════════════════════════════════
            // EXTRACTION HELPERS
            // ══════════════════════════════════════════════════════════════

            function extractPost(el) {
                const post_id     = derivePostId(el);
                const group_name  = getGroupName(el);
                const author_name = getAuthorName(el);
                const author_url  = getAuthorUrl(el);
                const timestamp   = getTimestamp(el);
                const content     = getContent(el);
                const post_url    = getPostUrl(el);
                const reactions   = getReactions(el);
                const comments    = getComments(el);
                const shares      = getShares(el);
                const images      = getImages(el);
                const has_video   = hasVideo(el);

                if (!post_id) return null;
                if (!author_name && !content && images.length === 0) return null;

                return {
                    post_id, group_name, author_name, author_url,
                    timestamp, content, post_url,
                    reactions, comments, shares,
                    images, has_video,
                    scraped_at: new Date().toISOString(),
                };
            }

            // ── Post ID ───────────────────────────────────────────────────
            function derivePostId(el) {
                const links = el.querySelectorAll('a[href]');

                // 1. Classic post permalink patterns + pfbid
                for (const a of links) {
                    const href = a.href || '';
                    const m1 = href.match(/(?:\\/posts\\/|story_fbid=|permalink\\/)([0-9]+)/);
                    if (m1) return m1[1];
                    const m2 = href.match(/pfbid([A-Za-z0-9]+)/);
                    if (m2) return 'pfb_' + m2[1];
                    const m3 = href.match(/[?&](?:fbid|v)=([0-9]+)/);
                    if (m3) return m3[1];
                }

                // 2. Author profile ID + content hash (stable across refreshes)
                const authorUrl = getAuthorUrl(el);
                const profileIdMatch = (authorUrl || '').match(/[?&]id=([0-9]+)/);
                const groupUserMatch = (authorUrl || '').match(/\\/user\\/([0-9]+)/);
                const authorSlugMatch = (authorUrl || '').match(/facebook\\.com\\/([^/?#]+)$/);
                const authorKey = profileIdMatch ? profileIdMatch[1]
                    : (groupUserMatch ? groupUserMatch[1]
                    : (authorSlugMatch ? authorSlugMatch[1] : ''));

                if (authorKey) {
                    const contentSeed = authorKey + '_' + (el.innerText || '').slice(0, 80);
                    let h = 0;
                    for (let i = 0; i < contentSeed.length; i++) h = (Math.imul(31, h) + contentSeed.charCodeAt(i)) | 0;
                    return 'aid_' + authorKey + '_' + Math.abs(h).toString(16);
                }

                // 3. Relative ?__cft__ timestamp link — hash it with content
                for (const a of links) {
                    const raw = a.getAttribute('href') || '';
                    if (raw.startsWith('?') && raw.includes('__cft__')) {
                        const seed = raw.slice(0, 100) + (el.innerText || '').slice(0, 60);
                        let h = 0;
                        for (let i = 0; i < seed.length; i++) h = (Math.imul(31, h) + seed.charCodeAt(i)) | 0;
                        return 'ts_' + Math.abs(h).toString(16);
                    }
                }

                // 4. Pure text hash last resort
                const txt = (el.innerText || '').slice(0, 100);
                if (txt.length < 10) return null;
                let h = 0;
                for (let i = 0; i < txt.length; i++) h = (Math.imul(31, h) + txt.charCodeAt(i)) | 0;
                return 'hash_' + Math.abs(h).toString(16);
            }

            // ── Group name ────────────────────────────────────────────────
            function getGroupName(el) {
                // Group link: <a href="/groups/ID/..." aria-label="Group Name">
                for (const a of el.querySelectorAll('a[href]')) {
                    const raw = a.getAttribute('href') || '';
                    if (!/\\/groups\\/[0-9]/.test(raw)) continue;
                    // Don't return the /user/ link inside a group (that's the author)
                    if (/\\/user\\//.test(raw)) continue;
                    const label = a.getAttribute('aria-label');
                    if (label && label.trim().length > 0) return label.trim();
                    const txt = (a.innerText || '').trim();
                    if (txt.length > 0 && txt.length < 120) return txt;
                }
                return null;
            }

            // ── Author name ───────────────────────────────────────────────
            function getAuthorName(el) {
                // "Actions for this post by X" gives us the author
                const actionBtn = el.querySelector('[aria-label^="Actions for this post by "]');
                if (actionBtn) {
                    const label = actionBtn.getAttribute('aria-label') || '';
                    const m = label.match(/^Actions for this post by (.+)$/i);
                    if (m) return m[1].trim();
                }
                const hideBtn = el.querySelector('[aria-label^="Hide post by "]');
                if (hideBtn) {
                    const label = hideBtn.getAttribute('aria-label') || '';
                    const m = label.match(/^Hide post by (.+)$/i);
                    if (m) return m[1].trim();
                }

                // Fallback structural selectors
                const candidates = [
                    'h2 strong', 'h3 strong', 'h4 strong',
                    'strong > span', 'strong',
                    'h2', 'h3',
                    'a[role="link"] span[dir]',
                ];
                for (const sel of candidates) {
                    const node = el.querySelector(sel);
                    if (node) {
                        const txt = node.innerText.trim();
                        if (txt.length > 0 && txt.length < 80) return txt;
                    }
                }
                return null;
            }

            // ── Author URL ────────────────────────────────────────────────
            function getAuthorUrl(el) {
                for (const a of el.querySelectorAll('a[href]')) {
                    const href = a.href || '';
                    const raw = a.getAttribute('href') || '';

                    // Group member: /groups/GID/user/UID/
                    const gm = href.match(/facebook\\.com\\/groups\\/[0-9]+\\/user\\/([0-9]+)/);
                    if (gm) {
                        return 'https://www.facebook.com/groups/' +
                            href.match(/groups\\/([0-9]+)/)[1] +
                            '/user/' + gm[1] + '/';
                    }

                    // profile.php?id=NNN
                    if (/facebook\\.com\\/profile\\.php/.test(href)) {
                        try {
                            const u = new URL(href);
                            const id = u.searchParams.get('id');
                            if (id) return 'https://www.facebook.com/profile.php?id=' + id;
                        } catch {}
                    }

                    // Named profile: /username (relative, no extra path)
                    if (/^\\/[a-zA-Z0-9._-]{3,60}$/.test(raw)) {
                        const skip = /^\\/(?:posts|stories|watch|groups|marketplace|pages|events|on|help|privacy|policies|business|gaming|saved|friends|reel)$/;
                        if (!skip.test(raw)) return 'https://www.facebook.com' + raw;
                    }

                    // Named profile absolute URL ending at username
                    if (/facebook\\.com\\/[a-zA-Z0-9._-]{3,60}$/.test(href.split('?')[0])) {
                        const slug = href.split('?')[0];
                        const skipWords = /\/(posts|stories|watch|groups|marketplace|pages|events|on|help|privacy|policies|business|gaming|saved|friends|reel)$/;
                        if (!skipWords.test(slug)) return slug;
                    }
                }
                return null;
            }

            // ── Timestamp ─────────────────────────────────────────────────
            function getTimestamp(el) {
                const abbr = el.querySelector('abbr[data-utime]');
                if (abbr) {
                    const u = parseInt(abbr.getAttribute('data-utime'));
                    if (!isNaN(u)) return new Date(u * 1000).toISOString();
                }
                const abbrT = el.querySelector('abbr[title]');
                if (abbrT) return abbrT.getAttribute('title');

                // aria-label on time-like elements (skip media descriptions & post actions)
                for (const span of el.querySelectorAll('span[aria-label], a[aria-label]')) {
                    const label = span.getAttribute('aria-label') || '';
                    if (/image|photo|video|may be|مقطع|صورة|like|comment|share|react|hide|actions/i.test(label)) continue;
                    // Require an actual date pattern: year 19xx/20xx, or relative time words
                    if (/\\b(19|20)\\d{2}\\b/.test(label) && label.length < 80) return label;
                    if (/\\b(yesterday|today|just now|hour|minute|second)\\b/i.test(label) && label.length < 80) return label;
                }

                // innerText of elements that look like relative times (not comment counts)
                for (const span of el.querySelectorAll('span, a')) {
                    const txt = (span.innerText || '').trim();
                    if (/comment|share|like|reaction/i.test(txt)) continue;
                    if (/^(yesterday|just now|\\d+[hmd]\\s*ago?)$/i.test(txt)
                        && txt.length < 25) {
                        return txt;
                    }
                }
                return null;
            }

            // ── Post content / text ───────────────────────────────────────
            function getContent(el) {
                const selectors = [
                    '[data-testid="post_message"]',
                    '[data-ad-comet-preview="message"]',
                    '[data-ad-preview="message"]',
                    '.userContent',
                    'div[style*="text-align"] span',
                ];
                for (const sel of selectors) {
                    const node = el.querySelector(sel);
                    if (node) {
                        const txt = node.innerText.trim()
                            .replace(/\\s*[…\\.]{0,3}\\s*See more\\s*$/i, '').trim();
                        if (txt.length > 5 && !/^facebook$/i.test(txt)) return txt;
                    }
                }
                // Fallback: collect longest dir="auto" block that looks like content
                const skipPattern = /^(like|comment|share|send|follow|see more|تعليق|مشاركة|أعجبني|facebook|×)$/i;
                const chunks = [];
                const seen = new Set();
                for (const node of el.querySelectorAll('p, div[dir="auto"], span[dir="auto"]')) {
                    const txt = node.innerText.trim();
                    if (txt.length < 20) continue;
                    if (skipPattern.test(txt)) continue;
                    if (seen.has(txt)) continue;
                    // Skip if parent already has matching content collected
                    let alreadyCovered = false;
                    for (const c of chunks) {
                        if (c.includes(txt.slice(0, 30))) { alreadyCovered = true; break; }
                    }
                    if (!alreadyCovered) {
                        seen.add(txt);
                        chunks.push(txt);
                    }
                }
                if (chunks.length === 0) return null;
                // Strip trailing "… See more" / "See more" artifacts
                return chunks[0].replace(/\\s*[…\\.]{0,3}\\s*See more\\s*$/i, '').trim();
            }

            // ── Post URL ──────────────────────────────────────────────────
            function getPostUrl(el) {
                for (const a of el.querySelectorAll('a[href]')) {
                    const href = a.href || '';
                    if (/\\/posts\\/|story_fbid=|permalink|pfbid/.test(href)) {
                        try {
                            const u = new URL(href);
                            ['__cft__', '__tn__', 'ref', 'refid'].forEach(k => u.searchParams.delete(k));
                            return u.toString();
                        } catch { return href; }
                    }
                }
                // Relative timestamp link
                for (const a of el.querySelectorAll('a[href]')) {
                    const raw = a.getAttribute('href') || '';
                    if (raw.startsWith('?') && raw.includes('__cft__')) {
                        return window.location.origin + window.location.pathname + raw;
                    }
                }
                return null;
            }

            // ── Reactions ─────────────────────────────────────────────────
            function getReactions(el) {
                // "Like: N people" format or "N reactions" — must have a count
                for (const node of el.querySelectorAll('[aria-label]')) {
                    const label = node.getAttribute('aria-label') || '';
                    // Skip action buttons like "Like X's post", "React to X's post"
                    if (/Like .+?'s post|React to .+?'s post/i.test(label)) continue;
                    if (/^Like:/i.test(label)) return label;
                    if (/\\b\\d[,.]?\\d*[KkMm]?\\b/.test(label) &&
                        /reaction|love|haha|wow|sad|angry/i.test(label)) return label;
                }
                // Fallback: visible reaction count number near a reaction icon
                for (const node of el.querySelectorAll('span, div')) {
                    const txt = (node.innerText || '').trim();
                    if (/^[0-9,]+[KkMm]?$/.test(txt) && node.closest('[aria-label*="reaction"], [aria-label*="Like:"]')) {
                        return txt;
                    }
                }
                const reactionArea = el.querySelector('[data-testid*="reaction"], [data-testid*="like-react"]');
                if (reactionArea) return reactionArea.innerText.trim();
                return null;
            }

            // ── Comments ──────────────────────────────────────────────────
            function getComments(el) {
                for (const node of el.querySelectorAll('span, a')) {
                    const txt = node.innerText.trim();
                    if (/^\\d+\\s*comments?$/i.test(txt)) return txt;
                }
                for (const node of el.querySelectorAll('[aria-label]')) {
                    const label = node.getAttribute('aria-label') || '';
                    if (/^\\d+\\s*comments?/i.test(label)) return label;
                }
                return null;
            }

            // ── Shares ────────────────────────────────────────────────────
            function getShares(el) {
                for (const node of el.querySelectorAll('span, a')) {
                    const txt = node.innerText.trim();
                    if (/^\\d+\\s*shares?$/i.test(txt)) return txt;
                    if (/^share$/i.test(txt)) {
                        const prev = node.previousSibling;
                        if (prev && /\\d/.test(prev.textContent || '')) return prev.textContent.trim() + ' shares';
                    }
                }
                return null;
            }

            // ── Images ────────────────────────────────────────────────────
            function getImages(el) {
                const seen = new Set();
                const results = [];
                for (const img of el.querySelectorAll('img')) {
                    const src = img.src || '';
                    if (!src || seen.has(src)) continue;
                    const w = img.naturalWidth || img.width || 0;
                    const h = img.naturalHeight || img.height || 0;
                    if ((w > 0 && w < 48) || (h > 0 && h < 48)) continue;
                    if (/p40x40|p60x60|_s\\.jpg|emoji|icon/i.test(src)) continue;
                    if (src.startsWith('data:')) continue;
                    seen.add(src);
                    results.push(src);
                }
                return results;
            }

            // ── Video detection ───────────────────────────────────────────
            function hasVideo(el) {
                return !!(
                    el.querySelector('video') ||
                    el.querySelector('[data-testid="video_container"]') ||
                    el.querySelector('[aria-label*="video" i]') ||
                    el.querySelector('div[class*="video"]')
                );
            }
        }
        """)
