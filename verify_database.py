from app import app, User

def verify_database():
    with app.app_context():
        # Check if the test user exists
        user = User.query.filter_by(email='testuser@example.com').first()
        if user:
            print(f"✓ Test user found: {user.username}")
            print(f"  Email: {user.email}")
            print(f"  Role: {user.role}")
            print(f"  ID: {user.id}")
        else:
            print("✗ Test user not found")
        
        # Check total users
        total_users = User.query.count()
        print(f"Total users in database: {total_users}")
        
        # List all users
        print("\nAll users:")
        print("-" * 50)
        users = User.query.all()
        for user in users:
            print(f"ID: {user.id:2d} | Username: {user.username:15} | Email: {user.email:25} | Role: {user.role}")

if __name__ == "__main__":
    verify_database()