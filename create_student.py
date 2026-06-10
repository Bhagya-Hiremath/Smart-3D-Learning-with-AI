from app import app, db, User
from werkzeug.security import generate_password_hash

def create_student_user():
    with app.app_context():
        # Check if student user already exists
        existing_user = User.query.filter_by(email='student@example.com').first()
        if existing_user:
            print("Student user already exists")
            return
        
        # Create student user
        hashed = generate_password_hash('student123', 'pbkdf2:sha256')
        user = User(username='student', email='student@example.com', password=hashed, role='student')
        db.session.add(user)
        db.session.commit()
        print("Student user created successfully")
        print("Email: student@example.com")
        print("Password: student123")

if __name__ == "__main__":
    create_student_user()