import tempfile
import unittest
from pathlib import Path

from login_log import read_events, summarize


class LoginLogTests(unittest.TestCase):
    def test_sample_counts(self):
        events, skipped = read_events(Path(__file__).parent / "sample_log.csv")
        statuses, failures = summarize(events)
        self.assertEqual(skipped, 0)
        self.assertEqual(statuses["success"], 3)
        self.assertEqual(statuses["failed"], 4)
        self.assertEqual(failures["sam"], 3)

    def test_invalid_rows_are_skipped(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "events.csv"
            path.write_text("timestamp,username,status\n1,alex,FAILED\n2,lee,unknown\n", encoding="utf-8")
            events, skipped = read_events(path)
            self.assertEqual(len(events), 1)
            self.assertEqual(events[0]["status"], "failed")
            self.assertEqual(skipped, 1)

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "events.csv"
            path.write_text("username,status\nalex,success\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_events(path)


if __name__ == "__main__":
    unittest.main()
