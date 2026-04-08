import unittest
from src.langgraph_agents.extensions.score_averager import *

class TestExt_score_averager(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(average_quality([0.8, 1.0]) == 0.9)
