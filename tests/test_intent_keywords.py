import unittest
from src.langgraph_agents.routers.intent_keywords import is_supported_intent

class TestIK(unittest.TestCase):
    def test_intent(self):
        self.assertTrue(is_supported_intent('research'))
        self.assertFalse(is_supported_intent('unknown'))
