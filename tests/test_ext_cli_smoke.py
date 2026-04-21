import unittest
from src.langgraph_agents.extensions.cli_smoke import *

class TestExt_cli_smoke(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(callable(verify_cli()))
