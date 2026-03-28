import unittest
from src.langgraph_agents.extensions.step_timer import *

class TestExt_step_timer(unittest.TestCase):
    def test_behavior(self):
        t=StepTimer()
        with t: pass
        self.assertGreaterEqual(t.ms, 0)
