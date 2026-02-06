import requests
import json

# Test the registration endpoint
BASE_URL = "http://localhost:8000"

# Test data for registration
test_user_data = {
    "name": "Test User",
    "email": "testuser@example.com",
    "password": "securepassword123"
}

print("Testing registration endpoint...")
try:
    response = requests.post(f"{BASE_URL}/api/auth/register", json=test_user_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")
    print(f"Response Text: {response.text}")
    
    if response.status_code == 200:
        print("Registration successful!")
        data = response.json()
        print(f"Token: {data.get('token', 'Not provided')}")
    else:
        print("Registration failed!")
        
except requests.exceptions.ConnectionError:
    print("Cannot connect to the server. Make sure the backend is running on http://localhost:8000")
except Exception as e:
    print(f"An error occurred: {e}")