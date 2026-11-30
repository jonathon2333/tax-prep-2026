import json
import unittest
from pathlib import Path
from scripts.retrieve import retrieve

ROOT = Path(__file__).resolve().parents[1]
ROWS = json.loads((ROOT / "evals/synthetic-sources.json").read_text())

class RetrievalTests(unittest.TestCase):
    def test_target_only(self):
        self.assertEqual([r["source_id"] for r in retrieve(ROWS, 2026, "DEMO", "wages")], ["S1"])

    def test_locator_and_year(self):
        a = retrieve(ROWS, 2025, "DEMO", "wages")[0]
        self.assertEqual((a["source_id"], a["locator"], a["tax_year"]), ("S2", "Box 1", 2025))

    def test_entity(self):
        self.assertEqual([r["source_id"] for r in retrieve(ROWS, 2026, "DEMO-B", "wages")], ["S5"])

    def test_no_match(self):
        self.assertEqual(retrieve(ROWS, 2026, "DEMO", "dividends"), [])

    def test_year_required(self):
        with self.assertRaises(ValueError):
            retrieve(ROWS, None, "DEMO", "wages")

    def test_query_required(self):
        with self.assertRaises(ValueError):
            retrieve(ROWS, 2026, "DEMO", "  %% ")

    def test_incomplete_record(self):
        with self.assertRaises(ValueError):
            retrieve([{"tax_year": 2026, "entity": "DEMO", "status": "usable"}], 2026, "DEMO", "wages")


if __name__ == "__main__":
    unittest.main()
