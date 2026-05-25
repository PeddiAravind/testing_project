"""Tests for utils module."""
import pytest


def test_greet():
    """Test greet function."""
    from utils import greet
    
    assert greet("Alice") == "Hello, Alice!"
    assert greet("Bob") == "Hello, Bob!"
    assert greet("") == "Hello, !"


def test_greet_special_characters():
    """Test greet with special characters."""
    from utils import greet
    
    assert greet("Alice@123") == "Hello, Alice@123!"


def test_factorial_base_cases():
    """Test factorial with base cases."""
    from utils import factorial
    
    assert factorial(0) == 1
    assert factorial(1) == 1


def test_factorial_positive_numbers():
    """Test factorial with positive integers."""
    from utils import factorial
    
    assert factorial(5) == 120
    assert factorial(3) == 6
    assert factorial(4) == 24


def test_factorial_two():
    """Test factorial of 2."""
    from utils import factorial
    
    assert factorial(2) == 2
