import unittest
from src.langgraph_agents.graph import build_agent_graph


class TestLangGraphWorkflow(unittest.TestCase):
    def test_compute_and_research_routing_paths(self):
        graph = build_agent_graph()
        res_math = graph.invoke(
            {"thread_id": "t-math", "user_query": "Calculate 25 * 4 + 10", "iteration": 0, "max_iterations": 3},
            config={"configurable": {"thread_id": "t-math"}},
        )
        self.assertEqual(res_math["intent"], "compute")
        self.assertTrue(res_math["approved"])
        self.assertIn("analyst", res_math["trace"])

        res_res = graph.invoke(
            {"thread_id": "t-res", "user_query": "Explain LangGraph checkpoint architecture", "iteration": 0, "max_iterations": 3},
            config={"configurable": {"thread_id": "t-res"}},
        )
        self.assertEqual(res_res["intent"], "research")
        self.assertIn("researcher", res_res["trace"])


if __name__ == "__main__":
    unittest.main()
