"""
media_downloader.py
===================
Handles downloading images and taking screenshots of video elements.

Images  → saved as  output/{post_id}/image_{n}.jpg
Videos  → saved as  output/{post_id}/video_{n}_screenshot.png
         (attempts to play the video for 1 second before screenshotting
          so you get an actual frame, not just a thumbnail/black screen)
"""

import asyncio
import re
from pathlib import Path
from urllib.parse import urlparse

import aiofiles


class MediaDownloader:

    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)

    # ── Images ─────────────────────────────────────────────────────────────

    async def download_image(self, page, url: str, post_id: str, index: int) -> str | None:
        """
        Download an image by opening its URL in a new tab of the same browser
        context — equivalent to right-click → Save Image As.  The new tab
        carries the full cookie jar so the CDN accepts the request.
        Returns the saved file path on success, None on failure.
        """
        if not url or not url.startswith("http"):
            return None

        folder = self._post_folder(post_id)
        ext    = self._image_ext(url)
        fname  = f"image_{index:02d}{ext}"
        dest   = folder / fname

        if dest.exists():
            return str(dest)

        img_page = await page.context.new_page()
        try:
            resp = await img_page.goto(url, wait_until="load", timeout=30_000)
            if resp is None or not resp.ok:
                status = resp.status if resp else "N/A"
                print(f"    [!] Image HTTP {status}: {url[:70]}")
                return None

            content = await resp.body()
            async with aiofiles.open(dest, "wb") as f:
                await f.write(content)

            return str(dest)

        except asyncio.TimeoutError:
            print(f"    [!] Image timed out: {url[:70]}")
        except Exception as e:
            print(f"    [!] Image error: {e}")
        finally:
            await img_page.close()

        return None

    # ── Videos ─────────────────────────────────────────────────────────────

    async def screenshot_video(self, page, video_element, post_id: str, index: int) -> str | None:
        """
        Scroll the video into view, try to play it briefly, then take a
        screenshot of the bounding box.
        Returns the relative file path on success, None on failure.
        """
        folder = self._post_folder(post_id)
        fname  = f"video_{index:02d}_screenshot.png"
        dest   = folder / fname

        if dest.exists():
            return str(dest)

        try:
            # Find the video element live on the page
            video_handles = await page.query_selector_all(
                "video, [data-testid='video_container']"
            )

            target = None
            for vh in video_handles:
                # Match by index (we process in order)
                target = vh
                break  # Use first unprocessed; caller tracks index separately

            if not target:
                return None

            # Scroll into view
            await target.scroll_into_view_if_needed()
            await asyncio.sleep(0.5)

            # Attempt to play the video for 1 second to get a real frame
            await page.evaluate(
                """(el) => {
                    if (el && el.tagName === 'VIDEO') {
                        el.muted = true;
                        el.play().catch(() => {});
                    }
                }""",
                target,
            )
            await asyncio.sleep(1.2)

            # Screenshot the element's bounding box
            await target.screenshot(path=str(dest))

            # Pause it again (polite)
            await page.evaluate(
                "(el) => { if (el && el.tagName === 'VIDEO') el.pause(); }",
                target,
            )

            return str(dest)

        except Exception as e:
            print(f"    [!] Video screenshot failed (post {post_id}, index {index}): {e}")

            # Fallback: full-page screenshot cropped to viewport area
            try:
                fallback = folder / f"video_{index:02d}_fallback.png"
                await page.screenshot(path=str(fallback), full_page=False)
                return str(fallback)
            except Exception:
                pass

        return None

    # ── Helpers ────────────────────────────────────────────────────────────

    def _post_folder(self, post_id: str) -> Path:
        folder = self.output_dir / post_id
        folder.mkdir(parents=True, exist_ok=True)
        return folder

    @staticmethod
    def _upgrade_image_quality(url: str) -> str:
        # Replace size suffix _s/_n/_q/_t → _o (original quality).
        # Do NOT strip any query params — CDN auth tokens (oh, oe, _nc_ht, etc.)
        # must be preserved or the request returns 403.
        return re.sub(r'_(s|n|q|t)\.(jpg|png|webp)', r'_o.\2', url, flags=re.I)

    @staticmethod
    def _image_ext(url: str) -> str:
        path = urlparse(url).path.lower()
        for ext in [".jpg", ".jpeg", ".png", ".webp", ".gif"]:
            if path.endswith(ext):
                return ext
        return ".jpg"  # default
