import pytest
from calculator import evaluate

def test_addition():
    assert evaluate("2+3") == "5"

def test_exponent():
    assert evaluate("2**3") == "8"

def test_parentheses():
    assert evaluate("(1+2)*3") == "9"

def test_with_spaces():
    assert evaluate(" 2 + 3 ") == "5"

def test_division_by_zero():
    assert evaluate("1/0") == "Division by zero"

def test_invalid_char():
    assert evaluate("2+3a") == "Error"