import unittest
from src.langgraph_agents.extensions.query_classifier import *

class TestExt_query_classifier(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(is_question('Explain LangGraph'))
