import json
import os
import unittest

from scripts.build_dataset import FIELDS, build_dataset

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class DatasetTests(unittest.TestCase):
    def test_generated_files_and_schema(self):
        data_dir = os.path.join(ROOT, "data")
        jsonl_path = os.path.join(data_dir, "models.jsonl")
        csv_path = os.path.join(data_dir, "models.csv")
        self.assertTrue(os.path.isfile(jsonl_path))
        self.assertTrue(os.path.isfile(csv_path))

        with open(jsonl_path, "r", encoding="utf-8") as fp:
            lines = [json.loads(ln) for ln in fp if ln.strip()]
        self.assertGreaterEqual(len(lines), 200)
        for row in lines:
            self.assertEqual(set(row.keys()), set(FIELDS))
            self.assertNotRegex(row["model_id"], r"(?i)uncensored|abliterat")


if __name__ == "__main__":
    unittest.main()
