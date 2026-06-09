# Facebook Feed Scraper

Scrapes your Facebook newsfeed — posts, images, and video screenshots —
and saves everything as structured JSON files plus media in a local folder.

---

## File Structure

```
fb_scraper/
├── scraper.py           ← Entry point / orchestrator
├── post_extractor.py    ← DOM parsing inside the browser
├── media_downloader.py  ← Image downloads + video screenshots
├── storage.py           ← JSON + folder output
├── requirements.txt
└── output/              ← Created automatically
    ├── index.json       ← Master list of all posts
    └── {post_id}/
        ├── post.json
        ├── image_00.jpg
        ├── image_01.jpg
        └── video_00_screenshot.png
```

---

## Setup

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Install Playwright's Chromium browser
playwright install chromium
```

---

## Usage

### Step 1 — Launch Chrome with remote debugging

**Windows:**
```
"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\tmp\chrome_debug"
```

**macOS:**
```
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --remote-debugging-port=9222 \
  --user-data-dir="/tmp/chrome_debug"
```

**Linux:**
```
google-chrome \
  --remote-debugging-port=9222 \
  --user-data-dir="/tmp/chrome_debug"
```

> ⚠️  Use a **separate** `--user-data-dir` from your normal Chrome profile
>     to avoid conflicts with your regular browser session.

### Step 2 — Log into Facebook

In the Chrome window that just opened, go to `https://www.facebook.com`
and log in normally.

### Step 3 — Run the scraper

```bash
# Collect 30 posts (default)
python scraper.py

# Collect a custom number of posts
python scraper.py --posts 100
```

---

## Output Format

### `output/index.json`
```json
{
  "generated_at": "2025-06-01T12:00:00+00:00",
  "total_posts": 30,
  "posts": [
    {
      "post_id": "1234567890",
      "author": "Jane Doe",
      "timestamp": "2025-05-31T10:30:00.000Z",
      "post_url": "https://www.facebook.com/permalink/1234567890",
      "images": ["output/1234567890/image_00.jpg"],
      "videos": ["output/1234567890/video_00_screenshot.png"],
      "scraped_at": "2025-06-01T12:00:00.000Z"
    }
  ]
}
```

### `output/{post_id}/post.json`
```json
{
  "post_id": "1234567890",
  "author_name": "Jane Doe",
  "author_url": "https://www.facebook.com/janedoe",
  "timestamp": "2025-05-31T10:30:00.000Z",
  "content": "Post text content...",
  "post_url": "https://www.facebook.com/permalink/1234567890",
  "reactions": "42 people reacted",
  "comments": "8 comments",
  "shares": "3 shares",
  "images": ["output/1234567890/image_00.jpg"],
  "video_screenshots": ["output/1234567890/video_00_screenshot.png"],
  "scraped_at": "2025-06-01T12:00:00.000Z"
}
```

---

## Configuration

Edit the top of `scraper.py` to change:

| Variable        | Default | Description                              |
|----------------|---------|------------------------------------------|
| `CDP_URL`       | `http://localhost:9222` | Chrome DevTools endpoint   |
| `OUTPUT_DIR`    | `output`  | Root folder for all output               |
| `TARGET_POSTS`  | `30`      | How many posts to collect                |
| `SCROLL_PAUSE`  | `2.5`     | Seconds to wait after each scroll        |
| `MAX_SCROLLS`   | `80`      | Max scroll attempts (safety cap)         |

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `Could not connect to Chrome` | Chrome must be launched with `--remote-debugging-port=9222` before running the script |
| Images are low resolution | Facebook CDN URLs are automatically upgraded to `_o` (original) quality — some posts may only have lower-res available |
| Video screenshot is black | The video may not have started playing; try increasing `SCROLL_PAUSE` |
| `0 posts saved` | Facebook's DOM structure may have changed — inspect the page and update selectors in `post_extractor.py` |

---

## Notes

- The scraper attaches to **your running browser session** — no passwords are
  ever stored or transmitted.
- Running this on your own feed for personal archiving purposes is the
  intended use case. Review Facebook's Terms of Service before using this
  on other users' profiles or pages.
