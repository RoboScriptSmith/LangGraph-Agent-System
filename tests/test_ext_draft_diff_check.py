import unittest
from src.langgraph_agents.extensions.draft_diff_check import *

class TestExt_draft_diff_check(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(changed_draft('a', 'b') and not changed_draft('x', ' x '))
