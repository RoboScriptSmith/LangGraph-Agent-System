import unittest
from src.langgraph_agents.extensions.sql_table_extractor import *

class TestExt_sql_table_extractor(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(extract_from_tables('SELECT * FROM tasks') == ['tasks'])
