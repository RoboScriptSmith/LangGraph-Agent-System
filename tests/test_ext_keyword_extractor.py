import unittest
from src.langgraph_agents.extensions.keyword_extractor import *

class TestExt_keyword_extractor(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue('langgraph' in extract_keywords('LangGraph runs graphs cleanly!'))
