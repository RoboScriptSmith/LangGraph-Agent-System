import unittest
from src.langgraph_agents.evals.quality_rubric import rubric_grade

class TestQR(unittest.TestCase):
    def test_grade(self):
        self.assertEqual(rubric_grade(0.9), 'A')
        self.assertEqual(rubric_grade(0.72), 'B')
