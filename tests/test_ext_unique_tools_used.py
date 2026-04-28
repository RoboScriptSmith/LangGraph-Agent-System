import unittest
from src.langgraph_agents.extensions.unique_tools_used import *

class TestExt_unique_tools_used(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(distinct_tools([{'tool': 'calculator'}]) == ['calculator'])
