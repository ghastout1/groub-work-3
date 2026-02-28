import requests
import time

# The URL where your Flask app is running
BASE_URL = "http://127.0.0.1:5000"

def run_tests():
    print("--- Starting HomeFinder Automated Tests ---\n")

    # 1. Test Registration
    print("1. Testing Registration...")
    user_data = {"email": "test_user@example.com", "password": "SecurePass123"}
    response = requests.post(f"{BASE_URL}/register", json=user_data)
    print(f"   Status: {response.status_code}, Message: {response.json().get('message')}")

    # 2. Test Login (Get 2FA Token)
    print("\n2. Testing Login (Credentials)...")
    response = requests.post(f"{BASE_URL}/login", json=user_data)
    if response.status_code == 200:
        # We capture the 'dev_token' returned in the response for testing purposes
        # In a real app, this would be sent via email.
        token_2fa = response.json().get('dev_token')
        print(f"   Status: {response.status_code} -> 2FA Token Generated: {token_2fa}")
        
        # 3. Test 2FA Verification
        print("\n3. Testing 2FA Verification...")
        verify_data = {"email": user_data["email"], "token": token_2fa}
        response = requests.post(f"{BASE_URL}/verify-2fa", json=verify_data)
        
        if response.status_code == 200:
            session_token = response.json().get('session_token')
            print(f"   Status: {response.status_code} -> Login Successful!")
            
            # 4. Test Property Search
            print("\n4. Testing Property Search...")
            response = requests.get(f"{BASE_URL}/properties?location=New York")
            print(f"   Status: {response.status_code} -> Found {len(response.json())} properties.")

            # 5. Test Admin Function (Adding a property)
            print("\n5. Testing Admin Add Property (Using regular user, expecting forbidden)...")
            headers = {"Authorization": session_token}
            prop_data = {"title": "Luxury Condo", "category": "Residential", "location": "New York", "price": 500000}
            response = requests.post(f"{BASE_URL}/admin/add-property", json=prop_data, headers=headers)
            print(f"   Status: {response.status_code} -> {response.json().get('message')}")
            print("   (This should fail because 'test_user' is not an admin)")
            
        else:
            print(f"   Status: {response.status_code} -> 2FA Failed")
    else:
        print(f"   Login Failed: {response.json()}")

if __name__ == "__main__":
    run_tests()