import unittest
from src.langgraph_agents.extensions.schema_summary import *

class TestExt_schema_summary(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue('thread_id' in state_keys())
