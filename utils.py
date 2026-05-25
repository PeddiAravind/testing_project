def greet(name):
    """Greet a person by name."""
    return f"Hello, {name}!"


def factorial(n):
    """
    Calculate factorial of n.
    
    Args:
        n: Non-negative integer
    
    Returns:
        Factorial of n
    """
    if n <= 1:
        return 1
    return n * factorial(n - 1)
