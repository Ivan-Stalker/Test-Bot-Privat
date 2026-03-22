import json
import os

DB_FILE = "users.json"

def get_users():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def add_user(user_id):
    users = get_users()
    if user_id not in users:
        users.append(user_id)
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(users, f, ensure_ascii=False, indent=4)

def is_user_subscribed(user_id):
    return user_id in get_users()
