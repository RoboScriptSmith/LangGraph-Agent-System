import unittest
from src.langgraph_agents.tools.text_chunker import chunk_text

class TestTC(unittest.TestCase):
    def test_chunk(self):
        parts = chunk_text('alpha beta gamma delta epsilon', max_chars=12)
        self.assertGreaterEqual(len(parts), 2)
