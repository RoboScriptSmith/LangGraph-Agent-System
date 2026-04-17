import unittest
from src.langgraph_agents.extensions.yaml_frontmatter_strip import *

class TestExt_yaml_frontmatter_strip(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(strip_code_fences('```json\n{}\n```') == '{}')
