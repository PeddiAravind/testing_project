"""Tests for main module."""
import pytest


def test_hello_world():
    """Test hello_world function."""
    from sample import hello_world
    
    # Capture output
    import io
    import sys
    
    captured_output = io.StringIO()
    sys.stdout = captured_output
    hello_world()
    sys.stdout = sys.__stdout__
    
    assert "Hello, World!" in captured_output.getvalue()


def test_add():
    """Test add function."""
    from sample import add
    
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_add_with_floats():
    """Test add function with float values."""
    from sample import add
    
    result = add(1.5, 2.5)
    assert result == 4.0


def test_calculator_class():
    """Test Calculator class."""
    from sample import Calculator
    
    calc = Calculator()
    assert calc.result == 0
    
    result = calc.multiply(3, 4)
    assert result == 12
    assert calc.result == 12


def test_calculator_multiply_negatives():
    """Test Calculator with negative numbers."""
    from sample import Calculator
    
    calc = Calculator()
    result = calc.multiply(-2, 3)
    assert result == -6
