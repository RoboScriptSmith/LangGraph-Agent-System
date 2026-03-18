import unittest
from src.langgraph_agents.evals.trace_asserts import assert_node_visited

class TestTA(unittest.TestCase):
    def test_trace(self):
        self.assertTrue(assert_node_visited(['supervisor:compute', 'planner'], 'supervisor'))
