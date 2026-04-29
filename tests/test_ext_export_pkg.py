import unittest
from src.langgraph_agents.extensions.export_pkg import *

class TestExt_export_pkg(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(callable(build_agent_graph))
