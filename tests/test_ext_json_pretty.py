import unittest
from src.langgraph_agents.extensions.json_pretty import *

class TestExt_json_pretty(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue('"a"' in pretty_json({'b': 2, 'a': 1}))
