import unittest
from src.langgraph_agents.tools.doc_loader import make_doc

class TestDL(unittest.TestCase):
    def test_doc(self):
        d = make_doc(' d1 ', ' Title ', ' Body ')
        self.assertEqual(d.doc_id, 'd1')
