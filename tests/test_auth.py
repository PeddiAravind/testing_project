"""Tests for auth module."""
import pytest


def test_login_success():
    """Test successful login."""
    from auth import login
    
    result = login("admin", "password123")
    assert "access_token" in result
    assert result["token_type"] == "bearer"


def test_login_failure():
    """Test failed login."""
    from auth import login
    
    result = login("admin", "wrongpassword")
    assert "error" in result
    assert result["error"] == "Invalid credentials"


def test_verify_token_valid():
    """Test token verification for valid token."""
    from auth import verify_token
    
    assert verify_token("token_xyz_123") is True
    assert verify_token("token_abc") is True


def test_verify_token_invalid():
    """Test token verification for invalid token."""
    from auth import verify_token
    
    assert verify_token("invalid") is False
    assert verify_token("xyz") is False


def test_logout():
    """Test logout function."""
    from auth import logout
    
    result = logout("token_xyz_123")
    assert "message" in result
    assert "logged out" in result["message"].lower()


def test_hash_password():
    """Test password hashing."""
    from auth import hash_password
    
    hashed = hash_password("mypassword")
    assert hashed.startswith("hashed_")
    assert hashed.endswith("_hash")
    assert "mypassword" in hashed


def test_auth_manager_register():
    """Test AuthManager user registration."""
    from auth import AuthManager
    
    manager = AuthManager()
    result = manager.register_user("john", "pass123", "john@example.com")
    assert result["message"] == "User registered successfully"
    
    # Try registering duplicate
    result = manager.register_user("john", "pass456", "john2@example.com")
    assert "error" in result


def test_auth_manager_authenticate():
    """Test AuthManager authentication."""
    from auth import AuthManager
    
    manager = AuthManager()
    manager.register_user("alice", "secret", "alice@example.com")
    
    token = manager.authenticate("alice", "secret")
    assert token is not None
    assert token.startswith("token_")
    
    # Wrong password
    token = manager.authenticate("alice", "wrong")
    assert token is None
    
    # Non-existent user
    token = manager.authenticate("nonexistent", "pass")
    assert token is None
