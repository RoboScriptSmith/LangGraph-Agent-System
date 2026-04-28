import unittest
from src.langgraph_agents.extensions.intent_histogram import *

class TestExt_intent_histogram(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(count_intents([{'intent': 'compute'}])['compute'] == 1)
