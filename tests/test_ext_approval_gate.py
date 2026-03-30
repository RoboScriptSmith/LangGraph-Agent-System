import unittest
from src.langgraph_agents.extensions.approval_gate import *

class TestExt_approval_gate(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(requires_approval('sql_audit', True) and not requires_approval('research', True))
