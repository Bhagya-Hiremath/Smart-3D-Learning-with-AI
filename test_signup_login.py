import requests

# Create a session to preserve cookies
session = requests.Session()

# Test signup with a new user
signup_url = "http://127.0.0.1:5000/signup"
signup_data = {
    "username": "testuser",
    "email": "testuser@example.com",
    "password": "testpassword123",
    "role": "admin"  # Try to signup as admin, but should be forced to student
}

print("Testing signup process...")
response = session.post(signup_url, data=signup_data)

if response.status_code == 200:
    print("Signup successful!")
    print(f"Response URL: {response.url}")
    print("Checking if user was created as student...")
    
    # Now try to login
    login_url = "http://127.0.0.1:5000/login"
    login_data = {
        "email": "testuser@example.com",
        "password": "testpassword123"
    }
    
    print("Testing login process...")
    response = session.post(login_url, data=login_data)
    
    if response.status_code == 200:
        print("Login successful!")
        if "Dashboard - Smart3D Learning" in response.text:
            print("Correctly redirected to student dashboard")
        elif "Admin Dashboard" in response.text:
            print("ERROR: Incorrectly redirected to admin dashboard")
        else:
            print("Redirected to unknown page")
        print(f"Response URL: {response.url}")
    else:
        print(f"Login failed. Status code: {response.status_code}")
else:
    print(f"Signup failed. Status code: {response.status_code}")
    print(f"Response text: {response.text[:200]}...")