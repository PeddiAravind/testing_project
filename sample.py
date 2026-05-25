def hello_world():
    """Print hello world message."""
    print("Hello, World!")


def add(a, b):
    """
    Add two numbers.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Sum of a and b
    """
    return a + b


class Calculator:
    """Simple calculator class."""
    
    def __init__(self):
        self.result = 0
    
    def multiply(self, x, y):
        """Multiply two numbers."""
        self.result = x * y
        return self.result
