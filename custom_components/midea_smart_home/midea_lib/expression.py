"""Midea Smart Home Expression Evaluator."""

import logging
import operator
import re
import ast
from typing import Union, Any, Optional

from .logger import prefix_logger

_LOGGER = logging.getLogger(__name__)
_LOGGER = prefix_logger(_LOGGER, "[expr]")

_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
    ast.Not: operator.not_,
}

_COMPARE_OPERATORS = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}


class ExpressionEvaluator:
    """Evaluates expressions and applies calculations to device data."""

    def __init__(self, calculate_config: Optional[dict] = None):
        self.calculate_config = calculate_config or {}

    def evaluate_expression(self, expression: str, data: dict) -> Union[str, int, float, bool, None]:
        """Evaluate a string expression using data variables."""
        def replace_var(match):
            var_name = match.group(1)
            if var_name in data:
                return str(data[var_name])
            return "0"

        if re.fullmatch(r'\[[a-zA-Z_][a-zA-Z0-9_]*\]', expression):
            var_name = expression[1:-1]
            return data.get(var_name)

        result_expr = re.sub(r'\[([a-zA-Z_][a-zA-Z0-9_]*)\]', replace_var, expression)

        preserve_functions = ['float', 'int', 'str', 'bool']
        result_expr = re.sub(r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b',
                           lambda m: str(data[m.group(1)]) if m.group(1) in data and m.group(1) not in preserve_functions else m.group(1),
                           result_expr)

        dangerous_patterns = ['__', 'import', 'exec', 'eval', 'compile', 'open', 'file', 'input']
        for pattern in dangerous_patterns:
            if pattern in result_expr.lower():
                _LOGGER.warning("dangerous pattern rejected: pattern=%s expression=%s", pattern, expression)
                return None

        try:
            allowed_names = {"float": float, "int": int, "str": str, "abs": abs, "round": round, "min": min, "max": max}
            node = ast.parse(result_expr, mode='eval')
            return self._evaluate_node(node, allowed_names)
        except (SyntaxError, ValueError, TypeError, NameError, AttributeError) as e:
            _LOGGER.warning("expression evaluation failed: expression=%s error=%s", expression, e)
            return None

    @classmethod
    def _evaluate_node(cls, node: ast.AST, names: dict[str, Any]) -> Any:
        """Evaluate an expression AST without using eval().

        Only literals, whitelisted names, arithmetic, comparisons, conditionals
        and calls to the whitelisted helper functions are allowed. Anything else
        raises ValueError so the caller can log it and fall back to a skip.
        """
        if isinstance(node, ast.Expression):
            return cls._evaluate_node(node.body, names)
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id not in names:
                raise ValueError(f"unknown name: {node.id}")
            return names[node.id]
        if isinstance(node, ast.BinOp):
            binary = _BINARY_OPERATORS.get(type(node.op))
            if binary is None:
                raise ValueError(f"unsupported operator: {type(node.op).__name__}")
            return binary(
                cls._evaluate_node(node.left, names),
                cls._evaluate_node(node.right, names),
            )
        if isinstance(node, ast.UnaryOp):
            unary = _UNARY_OPERATORS.get(type(node.op))
            if unary is None:
                raise ValueError(f"unsupported operator: {type(node.op).__name__}")
            return unary(cls._evaluate_node(node.operand, names))
        if isinstance(node, ast.BoolOp):
            is_and = isinstance(node.op, ast.And)
            value = None
            for item in node.values:
                value = cls._evaluate_node(item, names)
                if is_and and not value:
                    return value
                if not is_and and value:
                    return value
            return value
        if isinstance(node, ast.Compare):
            left = cls._evaluate_node(node.left, names)
            for compare_op, comparator in zip(node.ops, node.comparators):
                compare = _COMPARE_OPERATORS.get(type(compare_op))
                if compare is None:
                    raise ValueError(f"unsupported comparison: {type(compare_op).__name__}")
                right = cls._evaluate_node(comparator, names)
                if not compare(left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.IfExp):
            if cls._evaluate_node(node.test, names):
                return cls._evaluate_node(node.body, names)
            return cls._evaluate_node(node.orelse, names)
        if isinstance(node, (ast.List, ast.Tuple)):
            return [cls._evaluate_node(item, names) for item in node.elts]
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.keywords:
                raise ValueError("only calls to whitelisted helper functions are allowed")
            helper = names.get(node.func.id)
            if not callable(helper):
                raise ValueError(f"call denied: {node.func.id}")
            return helper(*[cls._evaluate_node(arg, names) for arg in node.args])
        raise ValueError(f"unsupported syntax: {type(node).__name__}")

    @staticmethod
    def _formula_attribute_names(formula: str) -> list[str]:
        """Return the attribute names referenced by a calculation formula."""
        return re.findall(r"\[([A-Za-z_][A-Za-z0-9_]*)\]", formula)

    @staticmethod
    def _output_name(lvalue: str) -> str:
        """Return the attribute name a calculation writes to."""
        if lvalue.startswith('[') and lvalue.endswith(']'):
            return lvalue[1:-1]
        return lvalue

    def _inputs_ready(self, formula: str, data: dict) -> bool:
        """Return True when every attribute referenced by the formula is set."""
        attributes = self._formula_attribute_names(formula)
        if not attributes:
            return False
        return all(data.get(attribute) is not None for attribute in attributes)

    def apply_calculations(self, data: dict) -> dict:
        """Apply configured calculations to the data."""
        if not data:
            return data

        get_calculations = self.calculate_config.get("get", [])
        for calc in get_calculations:
            lvalue = calc.get("lvalue")
            rvalue = calc.get("rvalue")
            if not (lvalue and rvalue):
                continue
            # Skip until all inputs are available so a partial report never
            # overwrites a derived value with a zero fallback.
            if not self._inputs_ready(rvalue, data):
                continue
            result = self.evaluate_expression(rvalue, data)
            if result is not None:
                data[self._output_name(lvalue)] = result

        return data

    def apply_set_calculations(self, controls: dict) -> dict:
        """Encode outgoing controls using the mapping's calculate.set rules."""
        if not controls:
            return controls

        set_calculations = self.calculate_config.get("set") or []
        if isinstance(set_calculations, dict):
            set_calculations = [
                {"lvalue": lvalue, "rvalue": rvalue}
                for lvalue, rvalue in set_calculations.items()
            ]

        context = dict(controls)
        result = dict(controls)
        for calc in set_calculations:
            lvalue = calc.get("lvalue")
            rvalue = calc.get("rvalue")
            if not (lvalue and rvalue):
                continue
            attributes = self._formula_attribute_names(rvalue)
            # Only encode controls that carry one of the formula's inputs;
            # otherwise unrelated commands (e.g. power) would be expanded.
            if not attributes or not any(attr in controls for attr in attributes):
                continue
            if not self._inputs_ready(rvalue, context):
                continue
            calculated = self.evaluate_expression(rvalue, context)
            if calculated is None:
                continue
            output = self._output_name(lvalue)
            result[output] = calculated
            context.update(result)
            for attr in attributes:
                if attr != output and attr in controls:
                    result.pop(attr, None)

        return result
