# tests/test_calc.py

from src.calc import evaluate_expression

def test_addition():
    assert evaluate_expression("1+2") == 3.0

def test_order_of_operations():
    assert evaluate_expression("2+3*4") == 14.0

def test_division():
    assert evaluate_expression("8/2") == 4.0

def test_invalid_chars():
    # The unsafe expression should be rejected as a string error response
    res = evaluate_expression("1+__import__('os').system('echo x')")
    assert isinstance(res, str)
