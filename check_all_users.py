from app import app, User

def check_all_users():
    with app.app_context():
        users = User.query.all()
        if users:
            print("All users in database:")
            print("-" * 50)
            for user in users:
                print(f"ID: {user.id}, Username: {user.username}, Email: {user.email}, Role: {user.role}")
        else:
            print("No users found in database")

if __name__ == "__main__":
    check_all_users()