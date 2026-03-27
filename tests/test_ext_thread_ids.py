import unittest
from src.langgraph_agents.extensions.thread_ids import *

class TestExt_thread_ids(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(new_thread_id('x').startswith('x-'))
