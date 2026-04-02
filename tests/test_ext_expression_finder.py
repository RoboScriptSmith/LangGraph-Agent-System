import unittest
from src.langgraph_agents.extensions.expression_finder import *

class TestExt_expression_finder(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(extract_expressions('Compute 12 * 5 now') == ['12 * 5'])
