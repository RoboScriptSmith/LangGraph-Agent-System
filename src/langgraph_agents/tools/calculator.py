"""Safe AST arithmetic evaluator preventing arbitrary code execution."""

import ast
import operator


_BINARY_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPS = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _eval_node(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPS:
        right = _eval_node(node.right)
        if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)) and right == 0:
            raise ZeroDivisionError("Division by zero is not permitted.")
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent exceeds safe limit.")
        return float(_BINARY_OPS[type(node.op)](_eval_node(node.left), right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return float(_UNARY_OPS[type(node.op)](_eval_node(node.operand)))
    raise ValueError(f"Unsupported arithmetic AST node: {type(node).__name__}")


def safe_eval_math(expression: str) -> float:
    cleaned = (expression or "").strip()
    if not cleaned or len(cleaned) > 120:
        raise ValueError("Expression must be 1-120 characters.")
    tree = ast.parse(cleaned, mode="eval")
    return round(_eval_node(tree), 6)
