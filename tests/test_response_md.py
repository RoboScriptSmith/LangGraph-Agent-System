import unittest
from src.langgraph_agents.formatting.response_md import render_markdown_summary

class TestRM(unittest.TestCase):
    def test_md(self):
        out = render_markdown_summary({'thread_id': 't1', 'intent': 'compute', 'quality_score': 0.9})
        self.assertIn('Thread `t1`', out)
