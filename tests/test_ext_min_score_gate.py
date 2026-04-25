import unittest
from src.langgraph_agents.extensions.min_score_gate import *

class TestExt_min_score_gate(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(meets_threshold(0.75, 0.7))
