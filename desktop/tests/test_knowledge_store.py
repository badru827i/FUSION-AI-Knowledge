import tempfile
import unittest
from pathlib import Path

from knowledge_store import KnowledgeStore


class KnowledgeStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.store = KnowledgeStore(Path(self.temp_dir.name) / "test.db")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_search_fact(self):
        self.store.add_fact("Galaxy phone", "Snapdragon processor supports mobile workloads.", "manual")
        results = self.store.search("Snapdragon")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["title"], "Galaxy phone")

    def test_reject_empty_fact(self):
        with self.assertRaises(ValueError):
            self.store.add_fact("", "Some content")

    def test_count(self):
        self.store.add_fact("One", "First fact")
        self.assertEqual(self.store.count(), 1)


if __name__ == "__main__":
    unittest.main()
