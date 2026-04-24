import unittest
from src.langgraph_agents.extensions.service_research_check import *

class TestExt_service_research_check(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(check_research()['intent'] == 'research')
