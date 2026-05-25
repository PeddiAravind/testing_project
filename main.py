"""Main application entry point."""

from sample import hello_world, add, Calculator
from utils import greet, factorial
from auth import login, verify_token
from api.routes import get_users, create_user
from models.user import User


def main():
    """Run the main application."""
    print("=== Test Documentation Project ===\n")
    
    # Test sample functions
    print("1. Hello World:")
    hello_world()
    
    print("\n2. Addition:")
    result = add(10, 20)
    print(f"10 + 20 = {result}")
    
    print("\n3. Calculator Class:")
    calc = Calculator()
    calc.multiply(5, 6)
    print(f"5 * 6 = {calc.result}")
    
    print("\n4. Greet Function:")
    print(greet("Developer"))
    
    print("\n5. Factorial:")
    print(f"Factorial of 5 = {factorial(5)}")
    
    print("\n6. Authentication:")
    login_result = login("admin", "password123")
    print(f"Login result: {login_result}")
    
    if "access_token" in login_result:
        token = login_result["access_token"]
        is_valid = verify_token(token)
        print(f"Token valid: {is_valid}")
    
    print("\n7. User Management:")
    users = get_users()
    print(f"Total users: {len(users)}")
    for user in users:
        print(f"  - {user['username']} ({user['email']})")
    
    print("\n8. User Model:")
    user = User(1, "alice", "alice@example.com")
    print(f"User: {user.username}")
    print(f"Email valid: {user.validate_email()}")
    print(f"User data: {user.to_dict()}")
    
    print("\n=== Application Completed Successfully ===")


if __name__ == "__main__":
    main()
