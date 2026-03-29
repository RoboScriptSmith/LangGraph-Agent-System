import unittest
from src.langgraph_agents.extensions.citation_linker import *

class TestExt_citation_linker(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(format_citations(['[lg-01] T: body']) == '[lg-01] T')
