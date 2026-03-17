import unittest
from src.langgraph_agents.policies.token_budget import remaining_budget

class TestTB(unittest.TestCase):
    def test_rem(self):
        self.assertEqual(remaining_budget(1000, 250), 750)
        self.assertEqual(remaining_budget(100, 150), 0)
