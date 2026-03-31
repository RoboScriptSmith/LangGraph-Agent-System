import unittest
from src.langgraph_agents.extensions.latency_budget import *

class TestExt_latency_budget(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(within_latency_slo(150.0, 200.0))
