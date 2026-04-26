import unittest
from src.langgraph_agents.extensions.payload_size_guard import *

class TestExt_payload_size_guard(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(within_payload_bytes('hello'))
