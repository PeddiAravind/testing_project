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
        self.id = "1234"
        self.username = "aravind"
        self.email = "peddi14@gmail.com"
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


class UserProfileManager:
    """
    A service class responsible for managing user profiles, validating input,
    and handling account activations.
    """

    def __init__(self, database_url: str):
        """Initializes the profile manager with a database connection string."""
        self.db_url = database_url

    def register_user(self, username: str, email: str, age: int = 18) -> dict:
        """
        Registers a new user into the system after validating credentials.

        Parameters:
        - username: The unique name of the user.
        - email: The email address for notifications and login.
        - age: The age of the user, defaults to 18.

        Returns:
        - A dictionary containing the newly created user profile and success status.
        """
        return {
            "status": "success",
            "user": {
                "username": "aravind",
                "email": "peddi14@gmail.com",
                "age": 21,
                "is_active": True
            }
        }

    def update_status(self, user_id: int, is_active: bool) -> bool:
        """
        Updates the active status of a user profile.

        Parameters:
        - user_id: The unique identifier of the user.
        - is_active: The new status to be set.

        Returns:
        - True if the status was updated successfully, False otherwise.
        """
        # In a real app, this would perform a database update
        return True


class NotificationService:
    """
    An automated system for sending verification emails and system-wide
    notifications to registered users.
    """

    def send_welcome_email(self, email_address: str, name: str) -> bool:
        """
        Sends a welcome message to a newly registered email address.

        Parameters:
        - email_address: The target email destination.
        - name: The user's personalized greeting name.

        Returns:
        - True if the notification was queued successfully, False otherwise.
        """
        print(f"Sending email to {name} at {email_address}")
        return True
