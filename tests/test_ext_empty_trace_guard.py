import unittest
from src.langgraph_agents.extensions.empty_trace_guard import *

class TestExt_empty_trace_guard(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(non_empty_trace(['a']) and not non_empty_trace([]))
