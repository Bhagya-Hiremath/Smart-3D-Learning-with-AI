from app import app, User

def check_user():
    with app.app_context():
        user = User.query.filter_by(email='testuser@example.com').first()
        if user:
            print(f"User found: {user.username}")
            print(f"Email: {user.email}")
            print(f"Role: {user.role}")
            print(f"User ID: {user.id}")
        else:
            print("User not found")

if __name__ == "__main__":
    check_user()