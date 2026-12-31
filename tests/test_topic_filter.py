#!/usr/bin/env python3
"""Unit tests for Research Topics Faceted Filter & Tag Navigation (Ticket 012 & Ticket 701)."""

from pathlib import Path
import re
import unittest

REPO_DIR = Path(__file__).resolve().parent.parent


class TestTopicFilter(unittest.TestCase):
    def test_topic_filter_js_exists_with_hash_and_aria(self):
        js_path = REPO_DIR / "js" / "topic_filter.js"
        self.assertTrue(js_path.is_file(), "js/topic_filter.js must exist")
        text = js_path.read_text(encoding="utf-8")
        self.assertIn("aria-pressed", text)
        self.assertIn("#topic=", text)
        self.assertIn("filterPublicationsByTopic", text)


if __name__ == "__main__":
    unittest.main()
