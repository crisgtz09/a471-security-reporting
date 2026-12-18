import csv,unittest
from pathlib import Path
from report import summarize
class Tests(unittest.TestCase):
    def records(self):
        with (Path(__file__).parents[1]/"examples"/"alerts.csv").open() as f:
            return list(csv.DictReader(f))
    def test_month_and_dedup(self):
        r=summarize(self.records(),"2026-06")
        self.assertEqual(r["unique_alerts"],4);self.assertEqual(r["sources"],{"endpoint":2,"email":2})
    def test_status_not_guessed(self):
        r=summarize(self.records(),"2026-07")
        self.assertEqual(r["dispositions"],[{"source":"email","state":"unknown","count":1}])
    def test_conflict(self):
        rows=self.records(); rows.append(dict(rows[0],state="resolved"))
        with self.assertRaises(ValueError): summarize(rows,"2026-06")
