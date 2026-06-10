import requests
import time

def comprehensive_test():
    # Create a session to preserve cookies
    session = requests.Session()
    
    # Use a unique email for testing
    timestamp = int(time.time())
    test_email = f"user{timestamp}@test.com"
    test_username = f"user{timestamp}"
    test_password = "testpassword123"
    
    print(f"Testing with email: {test_email}")
    
    # Test signup
    print("1. Testing signup process...")
    signup_url = "http://127.0.0.1:5000/signup"
    signup_data = {
        "username": test_username,
        "email": test_email,
        "password": test_password,
        "role": "admin"  # Try to signup as admin
    }
    
    try:
        response = session.post(signup_url, data=signup_data)
        if response.status_code == 200:
            print("   ✓ Signup successful")
            print(f"   Response URL: {response.url}")
        else:
            print(f"   ✗ Signup failed with status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Signup failed with exception: {e}")
        return False
    
    # Test login
    print("2. Testing login process...")
    login_url = "http://127.0.0.1:5000/login"
    login_data = {
        "email": test_email,
        "password": test_password
    }
    
    try:
        response = session.post(login_url, data=login_data)
        if response.status_code == 200:
            print("   ✓ Login successful")
            print(f"   Response URL: {response.url}")
            if "Dashboard - Smart3D Learning" in response.text:
                print("   ✓ Correctly redirected to student dashboard")
                return True
            elif "Admin Dashboard" in response.text:
                print("   ✗ Incorrectly redirected to admin dashboard")
                return False
            else:
                print("   ? Redirected to unknown page")
                return False
        else:
            print(f"   ✗ Login failed with status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ✗ Login failed with exception: {e}")
        return False

if __name__ == "__main__":
    success = comprehensive_test()
    if success:
        print("\n🎉 All tests passed!")
    else:
        print("\n❌ Tests failed!")