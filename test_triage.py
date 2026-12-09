import unittest
import json
from triage import validate_triage

class TriageTests(unittest.TestCase):
    def test_valid(self):
        result = validate_triage('{"category":"technical","priority":"normal","summary":"App error"}')
        self.assertTrue(result["requires_human_review"])
    def test_invalid_json(self):
        with self.assertRaises(ValueError):
            validate_triage("not JSON")
    def test_unknown_category(self):
        with self.assertRaises(ValueError):
            validate_triage('{"category":"execute","priority":"high","summary":"x"}')
    def test_extra_field(self):
        with self.assertRaises(ValueError):
            validate_triage(json.dumps({"category":"billing","priority":"low","summary":"x","action":"send"}))
    def test_duplicate_key(self):
        with self.assertRaises(ValueError):
            validate_triage('{"category":"billing","category":"technical","priority":"low","summary":"x"}')
    def test_blank_summary(self):
        with self.assertRaises(ValueError):
            validate_triage('{"category":"general","priority":"low","summary":" "}')
if __name__ == "__main__":
    unittest.main()
