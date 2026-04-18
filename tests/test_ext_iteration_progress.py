import unittest
from src.langgraph_agents.extensions.iteration_progress import *

class TestExt_iteration_progress(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(progress_pct(2, 4) == 50.0)
