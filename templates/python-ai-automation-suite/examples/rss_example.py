#!/usr/bin/env python3
"""Example: RSS Feed Ingestion"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.rss.ingestion import RSSIngester


def main():
    # Initialize ingester
    ingester = RSSIngester()

    # Example RSS feeds
    feeds = [
        'https://hnrss.org/frontpage',  # Hacker News
        'https://feeds.feedburner.com/TechCrunch/',  # TechCrunch
    ]

    for feed_url in feeds:
        print(f"\n{'=' * 80}")
        print(f"Fetching: {feed_url}")
        print(f"{'=' * 80}\n")

        try:
            # Fetch feed
            items = ingester.fetch(feed_url, limit=5)

            # Display items
            for i, item in enumerate(items, 1):
                print(f"{i}. {item['title']}")
                print(f"   Link: {item['link']}")
                print(f"   Published: {item['published']}")
                print()

            # Save to file
            output_file = f"output/feed_{feed_url.split('//')[-1].split('/')[0]}.json"
            ingester.save(items, output_file)
            print(f"Saved to: {output_file}\n")

        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == '__main__':
    main()
