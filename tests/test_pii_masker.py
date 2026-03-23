import unittest
from src.langgraph_agents.policies.pii_masker import sanitize_state_fields

class TestPM(unittest.TestCase):
    def test_scrub(self):
        res = sanitize_state_fields({'draft_response': 'Mail me at a@b.com'})
        self.assertIn('[REDACTED_EMAIL]', res['draft_response'])
