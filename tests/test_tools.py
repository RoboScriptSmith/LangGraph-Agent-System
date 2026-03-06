import unittest
from src.langgraph_agents.exceptions import ToolExecutionError
from src.langgraph_agents.tools.calculator import safe_eval_math
from src.langgraph_agents.tools.json_validator import validate_json_keys
from src.langgraph_agents.tools.registry import ToolRegistry
from src.langgraph_agents.tools.sql_read_guard import validate_readonly_sql


class TestTools(unittest.TestCase):
    def test_calculator_and_sql_guard(self):
        self.assertEqual(safe_eval_math("(12 + 8) * 3"), 60.0)
        with self.assertRaises(ZeroDivisionError):
            safe_eval_math("10 / 0")
        self.assertEqual(validate_readonly_sql("SELECT id, name FROM tasks;"), "SELECT id, name FROM tasks")
        with self.assertRaises(ValueError):
            validate_readonly_sql("DROP TABLE users")
        self.assertEqual(validate_json_keys('{"a": 1}', ["a"])["a"], 1)

    def test_registry_execution(self):
        reg = ToolRegistry()
        res = reg.execute("calculator", "7 * 6")
        self.assertEqual(res["output"]["result"], 42.0)
        with self.assertRaises(ToolExecutionError):
            reg.execute("missing_tool", "x")


if __name__ == "__main__":
    unittest.main()
