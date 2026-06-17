import sqlite3
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bookmark_kb.cli import add_bookmark, connect, search

class BookmarkKBTests(unittest.TestCase):
    def test_search_finds_tags(self):
        db = connect(":memory:")
        add_bookmark(db, "https://example.com", "Example", "docs", "Sample")
        self.assertEqual(search(db, "docs")[0][1], "Example")

if __name__ == "__main__":
    unittest.main()
