"""Tests for RSS module"""

import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.rss.ingestion import RSSIngester


class TestRSSIngester(unittest.TestCase):

    def setUp(self):
        self.ingester = RSSIngester()

    def test_fetch_feed(self):
        """Test fetching RSS feed"""
        items = self.ingester.fetch('https://hnrss.org/frontpage', limit=5)
        self.assertIsInstance(items, list)
        self.assertGreater(len(items), 0)
        self.assertIn('title', items[0])
        self.assertIn('link', items[0])

    def test_filter_by_keyword(self):
        """Test keyword filtering"""
        items = [
            {'title': 'Python Tutorial', 'description': 'Learn Python'},
            {'title': 'JavaScript Guide', 'description': 'Learn JS'},
            {'title': 'Python Best Practices', 'description': 'Advanced Python'},
        ]

        filtered = self.ingester.filter_by_keyword(items, 'Python')
        self.assertEqual(len(filtered), 2)

    def test_save_items(self):
        """Test saving items to file"""
        items = [{'title': 'Test', 'link': 'http://test.com'}]
        output_path = 'output/test_feed.json'

        os.makedirs('output', exist_ok=True)
        self.ingester.save(items, output_path)

        self.assertTrue(os.path.exists(output_path))

        # Cleanup
        if os.path.exists(output_path):
            os.remove(output_path)


if __name__ == '__main__':
    unittest.main()
