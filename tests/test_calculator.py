import pytest
from calculator import evaluate

def test_evaluate_simple_addition():
    assert evaluate("2+3") == "5"

def test_evaluate_complex_expression_with_spaces():
    assert evaluate(" ( 10 + 5 ) * 2 ") == "30"

def test_evaluate_division_by_zero():
    assert evaluate("5/0") == "Division by zero"

def test_evaluate_invalid_characters():
    assert evaluate("2 + a") == "Error"

def test_evaluate_empty_expression():
    assert evaluate("") == "Error"