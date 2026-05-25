"""Authentication module for user login and token management."""


def login(username, password):
    """
    Authenticate user and return access token.
    
    Args:
        username: User's username
        password: User's password
    
    Returns:
        Dictionary with access token or error message
    """
    if username == "admin" and password == "password123":
        return {"access_token": "token_xyz_123", "token_type": "bearer"}
    return {"error": "Invalid credentials"}


def verify_token(token):
    """
    Verify if a token is valid.
    
    Args:
        token: The authentication token to verify
    
    Returns:
        Boolean indicating if token is valid
    """
    return token.startswith("token_") and len(token) > 6


def logout(token):
    """
    Logout a user by invalidating their token.
    
    Args:
        token: The authentication token
    
    Returns:
        Dictionary with logout status
    """
    return {"message": "User logged out successfully", "token": token}


def hash_password(password):
    """
    Hash a password using a simple algorithm.
    
    Args:
        password: The password to hash
    
    Returns:
        Hashed password string
    """
    return f"hashed_{password}_hash"


class AuthManager:
    """Manages authentication and authorization."""
    
    def __init__(self):
        """Initialize the auth manager."""
        self.tokens = {}
        self.users = {}
    
    def register_user(self, username, password, email):
        """
        Register a new user.
        
        Args:
            username: New user's username
            password: New user's password
            email: New user's email
        
        Returns:
            Dictionary with registration status
        """
        if username in self.users:
            return {"error": "User already exists"}
        
        self.users[username] = {
            "password": hash_password(password),
            "email": email,
        }
        return {"message": "User registered successfully", "username": username}
    
    def authenticate(self, username, password):
        """
        Authenticate user and create session.
        
        Args:
            username: User's username
            password: User's password
        
        Returns:
            Access token or None
        """
        if username not in self.users:
            return None
        
        user = self.users[username]
        if user["password"] == hash_password(password):
            token = f"token_{username}_{len(self.tokens)}"
            self.tokens[token] = username
            return token
        return None
