import unittest
from workflow import suggest_route, demo_model


class WorkflowTests(unittest.TestCase):
    def test_review_required(self):
        result = suggest_route("Synthetic ticket", demo_model)
        self.assertEqual(result["state"], "awaiting_human_review")
        self.assertTrue(result["suggestion"]["requires_human_review"])

    def test_invalid_output(self):
        with self.assertRaises(ValueError):
            suggest_route("Synthetic ticket", lambda _: "{}")

    def test_empty_message(self):
        with self.assertRaises(ValueError):
            suggest_route(" ", demo_model)


if __name__ == "__main__":
    unittest.main()
