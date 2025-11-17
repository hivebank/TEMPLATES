"""RSS Feed Ingestion Module"""

import feedparser
import json
from datetime import datetime
from typing import List, Dict


class RSSIngester:
    """Fetch and parse RSS feeds"""

    def fetch(self, url: str, limit: int = 10) -> List[Dict]:
        """
        Fetch RSS feed from URL

        Args:
            url: RSS feed URL
            limit: Maximum number of items to fetch

        Returns:
            List of feed items
        """
        print(f"Fetching RSS feed from {url}...")

        feed = feedparser.parse(url)

        items = []
        for entry in feed.entries[:limit]:
            item = {
                'title': entry.get('title', ''),
                'link': entry.get('link', ''),
                'description': entry.get('summary', ''),
                'published': entry.get('published', ''),
                'author': entry.get('author', ''),
                'tags': [tag.term for tag in entry.get('tags', [])],
            }
            items.append(item)

        print(f"Fetched {len(items)} items")
        return items

    def save(self, items: List[Dict], output_path: str):
        """Save items to JSON file"""
        data = {
            'fetched_at': datetime.now().isoformat(),
            'count': len(items),
            'items': items
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def filter_by_keyword(self, items: List[Dict], keyword: str) -> List[Dict]:
        """Filter items by keyword in title or description"""
        return [
            item for item in items
            if keyword.lower() in item['title'].lower()
            or keyword.lower() in item['description'].lower()
        ]
