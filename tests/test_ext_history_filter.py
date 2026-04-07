import unittest
from src.langgraph_agents.extensions.history_filter import *

class TestExt_history_filter(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(len(filter_runs_by_intent([{'intent':'compute'},{'intent':'research'}], 'compute')) == 1)
