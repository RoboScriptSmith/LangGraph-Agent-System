import unittest
from src.langgraph_agents.policies.retry_limit import should_retry_node

class TestRL(unittest.TestCase):
    def test_retry(self):
        self.assertTrue(should_retry_node(1, 2))
        self.assertFalse(should_retry_node(2, 2))
