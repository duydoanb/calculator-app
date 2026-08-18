# src/calc.py

from typing import Union

def evaluate_expression(expr: str) -> Union[float, str]:
    """
    Evaluate a simple arithmetic expression containing numbers and + - * / and parentheses.
    Returns a float on success, or an error message string on failure.
    Note: uses Python eval on a sanitized expression — keep inputs restricted or replace with a parser for production.
    """
    try:
        # Very simple sanitation: allow digits, operators, parentheses, decimal point, spaces
        allowed = set("0123456789+-*/(). ")
        if not set(expr) <= allowed:
            return "Invalid characters"
        # Evaluate safely by restricting builtins and globals
        result = eval(expr, {"__builtins__": None}, {})
        return int(result) if int(result) == float(result) else float(result)
    except Exception as e:
        # return f"Error: {e}"
        return f"ERROR"
