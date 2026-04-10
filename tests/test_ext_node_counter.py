import unittest
from src.langgraph_agents.extensions.node_counter import *

class TestExt_node_counter(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(count_nodes(['supervisor', 'planner']) == 2)
