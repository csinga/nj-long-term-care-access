import json
from pathlib import Path
import unittest

import care as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_breaks(self):
        self.assertEqual(model.analyze(self.sample)["residents"], {"high":100,"moderate":45,"low":55})

    def test_empty(self):
        self.sample["facilities"].clear()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)


if __name__ == "__main__":
    unittest.main()
