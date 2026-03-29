"""
Run this script ONCE to create your first admin, teacher, and student accounts.
Usage: python seed_users.py

For student accounts, link them to a MongoDB student _id so they can view their own profile.
"""
import bcrypt
from pymongo import MongoClient
from dotenv import load_dotenv
from bson import ObjectId
import os

load_dotenv()

client = MongoClient(os.environ.get('MONGO_URI'))
db = client[os.environ.get('DB_NAME', 'student_db')]

def create_user(username, password, role, name, student_id=None):
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    existing = db.users.find_one({'username': username})
    if existing:
        print(f"User '{username}' already exists. Skipping.")
        return
    doc = {
        'username': username,
        'password': hashed,
        'role': role,
        'name': name,
        'student_id': ObjectId(student_id) if student_id else None,
    }
    db.users.insert_one(doc)
    print(f"Created {role}: {username}")

if __name__ == '__main__':
    # Create admin account
    create_user(
        username='admin',
        password='admin123',     # Change this!
        role='admin',
        name='Admin'
    )
    # Create a teacher account
    create_user(
        username='teacher1',
        password='teacher123',   # Change this!
        role='teacher',
        name='Teacher One'
    )
    # --- Student account example ---
    # Replace <STUDENT_OBJECT_ID> with the actual MongoDB _id of the student document.
    # create_user(
    #     username='roll_number_here',
    #     password='student123',
    #     role='student',
    #     name='Student Name',
    #     student_id='<STUDENT_OBJECT_ID>'
    # )

    print("\nDone! Please change the passwords after first login.")
    print("Login at: http://localhost:5000/login")
    print("\nStudent accounts: uncomment the student block above and set the correct student_id.")
