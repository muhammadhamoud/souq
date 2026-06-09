"""
storage.py
==========
Handles writing post data to disk.

Layout
------
output/
├── index.json                  ← master list of all scraped posts
└── {post_id}/
    ├── post.json               ← full post record
    ├── image_00.jpg
    ├── image_01.jpg
    └── video_00_screenshot.png
"""

import json
from pathlib import Path
from datetime import datetime, timezone


class Storage:

    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self._posts: list[dict] = []

    def save_post(self, post: dict) -> None:
        """
        Write a single post's JSON file and append to the in-memory index.
        """
        post_id = post.get("post_id", "unknown")
        folder  = self.output_dir / post_id
        folder.mkdir(parents=True, exist_ok=True)

        post_file = folder / "post.json"
        with open(post_file, "w", encoding="utf-8") as f:
            json.dump(post, f, ensure_ascii=False, indent=2)

        # Keep a lightweight summary in the index
        self._posts.append({
            "post_id"   : post_id,
            "author"    : post.get("author_name"),
            "timestamp" : post.get("timestamp"),
            "post_url"  : post.get("post_url"),
            "images"    : post.get("images", []),
            "videos"    : post.get("video_screenshots", []),
            "scraped_at": post.get("scraped_at"),
        })

    def write_index(self) -> None:
        """
        Write (or overwrite) the master index.json in the output root.
        """
        index = {
            "generated_at" : datetime.now(timezone.utc).isoformat(),
            "total_posts"  : len(self._posts),
            "posts"        : self._posts,
        }
        index_file = self.output_dir / "index.json"
        with open(index_file, "w", encoding="utf-8") as f:
            json.dump(index, f, ensure_ascii=False, indent=2)

    def load_existing_ids(self) -> set[str]:
        """
        Scan the output directory for already-scraped post IDs.
        Useful for resuming an interrupted session without duplicates.
        """
        ids = set()
        for folder in self.output_dir.iterdir():
            if folder.is_dir():
                ids.add(folder.name)
        return ids
