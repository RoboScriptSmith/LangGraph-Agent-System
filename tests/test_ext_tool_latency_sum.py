import unittest
from src.langgraph_agents.extensions.tool_latency_sum import *

class TestExt_tool_latency_sum(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(total_tool_ms([{'elapsed_ms': 1.2}, {'elapsed_ms': 2.3}]) == 3.5)
