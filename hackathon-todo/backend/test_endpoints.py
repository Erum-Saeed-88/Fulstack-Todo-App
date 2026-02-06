import requests

# Test the root and health endpoints
BASE_URL = "http://localhost:8000"

print("Testing root endpoint...")
try:
    response = requests.get(f"{BASE_URL}/")
    print(f"Root endpoint - Status Code: {response.status_code}")
    print(f"Root endpoint - Response: {response.text}")
except Exception as e:
    print(f"Error accessing root endpoint: {e}")

print("\nTesting health endpoint...")
try:
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health endpoint - Status Code: {response.status_code}")
    print(f"Health endpoint - Response: {response.text}")
except Exception as e:
    print(f"Error accessing health endpoint: {e}")

print("\nTesting API auth endpoints...")
try:
    response = requests.get(f"{BASE_URL}/api/auth/me")
    print(f"Auth/me endpoint - Status Code: {response.status_code}")
except Exception as e:
    print(f"Error accessing auth/me endpoint: {e}")