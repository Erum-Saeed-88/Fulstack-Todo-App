import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from sqlmodel import Session
from src.database import engine
from src.models.user import User, UserCreate
from src.services.auth_service import get_password_hash

# Create a test user directly to see if there are any issues
def test_user_creation():
    try:
        # Create a new user object
        user_data = {
            "name": "Test User",
            "email": "test@example.com",
            "password": "securepassword123"
        }
        
        # Hash the password
        hashed_password = get_password_hash(user_data["password"])
        
        # Create user instance
        db_user = User(
            name=user_data["name"],
            email=user_data["email"],
            password_hash=hashed_password
        )
        
        print("User object created successfully")
        print(f"User ID: {db_user.id}")
        print(f"User email: {db_user.email}")
        
        # Try to save to database
        with Session(engine) as session:
            session.add(db_user)
            session.commit()
            session.refresh(db_user)
            
        print("User saved to database successfully")
        
    except Exception as e:
        print(f"Error creating user: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_user_creation()