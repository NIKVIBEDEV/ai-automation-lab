import io
import json
import unittest
from unittest.mock import patch
from knowledge import retrieve, grounded_prompt
from security import RateLimiter, authorized
from llm_adapter import request_model

class AdvancedTests(unittest.TestCase):
    def test_retrieval(self):
        self.assertEqual(retrieve("invoice totals")[0]["id"], "billing")
        self.assertEqual(retrieve("zzzz"), [])
        self.assertEqual(grounded_prompt("zzzz")["reference_context"], [])
    def test_auth(self):
        self.assertTrue(authorized("Bearer demo", "demo"))
        self.assertFalse(authorized("Bearer wrong", "demo"))
        self.assertFalse(authorized("Bearer ", ""))
    def test_limit(self):
        now = [0]
        limiter = RateLimiter(2, 10, lambda: now[0])
        self.assertTrue(limiter.allow())
        self.assertTrue(limiter.allow())
        self.assertFalse(limiter.allow())
        now[0] = 10
        self.assertTrue(limiter.allow())
    def test_live_disabled(self):
        with patch.dict("os.environ", {"ENABLE_LIVE_LLM":"0"}):
            with self.assertRaises(RuntimeError):
                request_model("synthetic")
    def test_mock_provider(self):
        payload = {"choices":[{"message":{"content":"{}"}}]}
        def opener(req, timeout):
            self.assertEqual(req.full_url, "https://api.openai.com/v1/chat/completions")
            self.assertEqual(req.get_header("Authorization"), "Bearer test-only")
            return io.BytesIO(json.dumps(payload).encode())
        with patch.dict("os.environ", {"ENABLE_LIVE_LLM":"1","OPENAI_API_KEY":"test-only","OPENAI_MODEL":"example"}):
            self.assertEqual(request_model("synthetic", opener=opener), "{}")

if __name__ == "__main__":
    unittest.main()
