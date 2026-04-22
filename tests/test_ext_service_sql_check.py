import unittest
from src.langgraph_agents.extensions.service_sql_check import *

class TestExt_service_sql_check(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(make_mem_service().run('Audit SELECT id FROM runs')['intent'] == 'sql_audit')
