import requests

# Create a session to preserve cookies
session = requests.Session()

# First, log in as admin
login_url = "http://127.0.0.1:5000/login"
login_data = {
    "email": "admin@example.com",
    "password": "admin123"
}

print("Logging in as admin...")
response = session.post(login_url, data=login_data)

if response.status_code == 200:
    print("Login successful!")
    
    # Now try to add a new admin
    add_admin_url = "http://127.0.0.1:5000/add_admin"
    new_admin_data = {
        "username": "testadmin",
        "email": "testadmin@example.com",
        "password": "testpassword123"
    }
    
    print("Adding new admin...")
    response = session.post(add_admin_url, data=new_admin_data)
    
    if response.status_code == 200:
        print("Admin added successfully!")
        # Check if we're still on the admin dashboard
        if "Admin Dashboard" in response.text:
            print("Successfully redirected to admin dashboard")
        else:
            print("Redirected to:", response.url)
    else:
        print(f"Failed to add admin. Status code: {response.status_code}")
else:
    print(f"Login failed. Status code: {response.status_code}")