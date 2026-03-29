import unittest
from src.langgraph_agents.extensions.plan_formatter import *

class TestExt_plan_formatter(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue('1. A' in format_plan_bullets(['A','B']))
