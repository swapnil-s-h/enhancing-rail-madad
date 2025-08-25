admin_users = {
    "cleaningAdmin": {"password": "cleaning@123", "department": "cleaning"},
    "electricalAdmin": {"password": "electrical@123", "department": "electrical"},
    "garbageAdmin": {"password": "garbage@123", "department": "garbage"},
    "damageAdmin": {"password": "damage@123", "department": "damage"},
}

def authenticate_admin(username: str, password: str):
    admin = admin_users.get(username)
    if admin and admin["password"] == password:
        return {"username": username, "department": admin["department"]}
    return None
