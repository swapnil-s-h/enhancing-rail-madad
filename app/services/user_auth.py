from app.services.db import get_connection
from passlib.hash import bcrypt

def create_user(username: str, email: str, password: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    hashed_pw = bcrypt.hash(password)
    try:
        cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", 
                       (username, email, hashed_pw))
        conn.commit()
        return True
    except Exception:
        return False
    finally:
        cursor.close()
        conn.close()

def authenticate_user(username: str, password: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result and bcrypt.verify(password, result[0]):
        return True
    return False

def get_user_by_email(email: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email FROM users WHERE username = %s", (email,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()

    if result:
        return {
            "id": result[0],
            "username": result[1],
            "email": result[2]
        }
    return None
