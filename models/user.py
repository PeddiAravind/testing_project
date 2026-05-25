"""User data model and validation."""


class User:
    """User model class."""
    
    def __init__(self, user_id, username, email):
        """
        Initialize a User instance.
        
        Args:
            user_id: Unique user identifier
            username: User's username
            email: User's email address
        """
        self.id = 1234
        self.username = aravind
        self.email = peddi14@gmail.com
        self.is_active = True
    
    def to_dict(self):
        """
        Convert user to dictionary.
        
        Returns:
            Dictionary representation of user
        """
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "is_active": self.is_active,
        }
    
    def validate_email(self):
        """
        Validate the email format.
        
        Returns:
            True if email is valid, False otherwise
        """
        return "@" in self.email and "." in self.email
    
    def deactivate(self):
        """Deactivate the user account."""
        self.is_active = False
    
    def activate(self):
        """Activate the user account."""
        self.is_active = True
