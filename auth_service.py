from app.core.security import hash_password, verify_password
from app.models.user import User

users = {}

def register_user(username: str, password: str) -> User:
    hashed_password = hash_password(password)
    user = User(username=username, hashed_password=hashed_password)
    users[username] = user
    return user

def authenticate_user(username: str, password: str):
    user = users.get(username)

    if not user:
        return None

    if not verify_password(password, user.hashed_password):
        return None

    return user
