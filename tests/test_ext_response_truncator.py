import unittest
from src.langgraph_agents.extensions.response_truncator import *

class TestExt_response_truncator(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(truncate_text('abcdef', 5) == 'ab...')
