import unittest
from src.langgraph_agents.extensions.fallback_handler import *

class TestExt_fallback_handler(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue('summary for:' in default_fallback_answer('test'))
