import unittest
from src.langgraph_agents.extensions.env_summary import *

class TestExt_env_summary(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue('model' in settings_dict())
