from app import app, User

def user_stats():
    with app.app_context():
        total_users = User.query.count()
        admin_users = User.query.filter_by(role='admin').count()
        student_users = User.query.filter_by(role='student').count()
        
        print(f"Total users: {total_users}")
        print(f"Admin users: {admin_users}")
        print(f"Student users: {student_users}")
        
        # Check for duplicate emails
        emails = []
        duplicates = []
        users = User.query.all()
        for user in users:
            if user.email in emails:
                duplicates.append(user.email)
            else:
                emails.append(user.email)
        
        if duplicates:
            print(f"Duplicate emails found: {duplicates}")
        else:
            print("No duplicate emails found")

if __name__ == "__main__":
    user_stats()