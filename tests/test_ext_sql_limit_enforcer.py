import unittest
from src.langgraph_agents.extensions.sql_limit_enforcer import *

class TestExt_sql_limit_enforcer(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(append_limit_if_missing('SELECT * FROM t') == 'SELECT * FROM t LIMIT 100')
