import unittest
from api import route, MAX_BODY

class ApiTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(route("GET", "/health")[0], 200)
    def test_triage(self):
        status, payload = route("POST", "/v1/triage", b'{"message":"Synthetic example"}')
        self.assertEqual(status, 200)
        self.assertEqual(payload["state"], "awaiting_human_review")
    def test_bad_json(self):
        self.assertEqual(route("POST", "/v1/triage", b"invalid")[0], 400)
    def test_bad_schema(self):
        self.assertEqual(route("POST", "/v1/triage", b'{"message":42}')[0], 400)
    def test_large_request(self):
        self.assertEqual(route("POST", "/v1/triage", b"x" * (MAX_BODY + 1))[0], 413)
    def test_unknown_path(self):
        self.assertEqual(route("GET", "/unknown")[0], 404)

if __name__ == "__main__":
    unittest.main()
