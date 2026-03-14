import unittest
from src.langgraph_agents.checkpointer_sqlite import create_default_checkpointer

class TestCP(unittest.TestCase):
    def test_factory(self):
        self.assertIsNotNone(create_default_checkpointer())
