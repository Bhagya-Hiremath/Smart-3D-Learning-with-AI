from app import app, User

def check_specific_user():
    with app.app_context():
        # Check the user created in the comprehensive test
        user = User.query.filter_by(email='user1763998187@test.com').first()
        if user:
            print(f"User found: {user.username}")
            print(f"Email: {user.email}")
            print(f"Role: {user.role}")
            print(f"User ID: {user.id}")
        else:
            print("User not found")

if __name__ == "__main__":
    check_specific_user()