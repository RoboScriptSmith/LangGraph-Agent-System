import unittest
from src.langgraph_agents.extensions.tool_schema_export import *

class TestExt_tool_schema_export(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(len(export_tool_manifest()) == 3)
