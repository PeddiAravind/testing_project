"""API route definitions for the application."""


def get_users():
    """
    Get all users.
    
    Returns:
        List of user dictionaries
    """
    return [
        {"id": 1, "username": "alice", "email": "alice@example.com"},
        {"id": 2, "username": "bob", "email": "bob@example.com"},
    ]


def create_user(username, email):
    """
    Create a new user.
    
    Args:
        username: User's username
        email: User's email address
    
    Returns:
        Dictionary with user data and ID
    """
    return {"id": 3, "username": username, "email": email, "created": True}


def get_user(user_id):
    """
    Get a specific user by ID.
    
    Args:
        user_id: The ID of the user to retrieve
    
    Returns:
        User dictionary or None if not found
    """
    users = get_users()
    for user in users:
        if user["id"] == user_id:
            return user
    return None


def update_user(user_id, username=None, email=None):
    """
    Update a user's information.
    
    Args:
        user_id: The ID of the user
        username: New username (optional)
        email: New email (optional)
    
    Returns:
        Updated user dictionary
    """
    return {"id": user_id, "username": username, "email": email, "updated": True}


def delete_user(user_id):
    """
    Delete a user by ID.
    
    Args:
        user_id: The ID of the user to delete
    
    Returns:
        Dictionary with deletion status
    """
    return {"id": user_id, "deleted": True, "message": f"User {user_id} deleted"}
