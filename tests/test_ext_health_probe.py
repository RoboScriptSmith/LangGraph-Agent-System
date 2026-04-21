import unittest
from src.langgraph_agents.extensions.health_probe import *

class TestExt_health_probe(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(liveness_status()['alive'])
