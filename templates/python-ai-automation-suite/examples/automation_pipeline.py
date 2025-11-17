#!/usr/bin/env python3
"""Example: Complete Automation Pipeline"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.rss.ingestion import RSSIngester
from src.tts.generator import TTSGenerator
from src.screenshot.capture import ScreenshotCapture


def main():
    print("Complete Automation Pipeline Example")
    print("=" * 80)

    # Step 1: Fetch RSS feed
    print("\n[1/3] Fetching RSS feed...")
    ingester = RSSIngester()
    items = ingester.fetch('https://hnrss.org/frontpage', limit=3)

    # Step 2: Generate speech for first article
    print("\n[2/3] Generating speech from article...")
    if items:
        first_item = items[0]
        text = f"{first_item['title']}. {first_item['description']}"

        tts = TTSGenerator()
        tts.generate(text, 'output/article_speech.mp3')

    # Step 3: Capture screenshots of article links
    print("\n[3/3] Capturing screenshots...")
    capture = ScreenshotCapture()

    for i, item in enumerate(items[:2]):  # Screenshot first 2
        url = item['link']
        output = f"output/article_{i+1}_screenshot.png"

        try:
            capture.capture(url, output)
        except Exception as e:
            print(f"  Failed to capture {url}: {e}")

    print("\n" + "=" * 80)
    print("Pipeline completed!")
    print("Check the output/ directory for results")


if __name__ == '__main__':
    main()
