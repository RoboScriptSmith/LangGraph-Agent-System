import unittest
from src.langgraph_agents.extensions.cost_estimator import *

class TestExt_cost_estimator(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(estimate_graph_cost(4) == 0.002)
