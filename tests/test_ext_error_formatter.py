import unittest
from src.langgraph_agents.extensions.error_formatter import *

class TestExt_error_formatter(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(format_error_payload('bad', 'msg')['error'] == 'bad')
