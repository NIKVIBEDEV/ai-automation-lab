import unittest
from evaluation import evaluate

class EvaluationTests(unittest.TestCase):
    def test_fixture_contract(self):
        report = evaluate()
        self.assertEqual(report["total"], 6)
        self.assertEqual(report["passed"], report["total"])

if __name__ == "__main__":
    unittest.main()
