from app import app, db, User
from werkzeug.security import generate_password_hash

def create_admin_user():
    with app.app_context():
        # Check if admin user already exists
        existing_user = User.query.filter_by(email='admin@example.com').first()
        if existing_user:
            print("Admin user already exists")
            return
        
        # Create admin user
        hashed = generate_password_hash('admin123', 'pbkdf2:sha256')
        user = User(username='admin', email='admin@example.com', password=hashed, role='admin')
        db.session.add(user)
        db.session.commit()
        print("Admin user created successfully")
        print("Email: admin@example.com")
        print("Password: admin123")

if __name__ == "__main__":
    create_admin_user()