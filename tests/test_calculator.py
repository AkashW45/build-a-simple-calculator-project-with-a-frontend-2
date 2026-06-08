import sys
import os

# Ensure the parent directory (project root) is in sys.path so we can import calculator
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from calculator import evaluate


def test_evaluate_addition():
    """Basic addition: 2+3 should return '5'"""
    assert evaluate("2+3") == "5"


def test_evaluate_exponent():
    """Exponentiation using **: 2**3 should return '8'"""
    assert evaluate("2**3") == "8"


def test_evaluate_parentheses():
    """Parentheses and operator precedence: (1+2)*3 should return '9'"""
    assert evaluate("(1+2)*3") == "9"


def test_evaluate_with_spaces():
    """Spaces should be ignored: ' 2 + 3 ' should return '5'"""
    assert evaluate(" 2 + 3 ") == "5"


def test_evaluate_invalid_characters():
    """Non-allowed characters (letters) should return 'Error'"""
    assert evaluate("2+abc") == "Error"


def test_evaluate_division_by_zero():
    """Division by zero should return the specific error message"""
    assert evaluate("1/0") == "Division by zero"