"""Verify login credentials using users stored in data/users.json.

The module loads the JSON user data when the login function is called.
It supports checking a username and password against the stored user hash.
"""

import json
import hashlib

def login(user_name, password):
    """Check a username and password against the stored user data.

    The function reads data/users.json and finds the user by name.
    It hashes the entered password with the user's stored salt and compares
    the result with the stored password hash. It returns True on a match,
    and False otherwise, including when the user is not found.
    """

    with open("data/users.json", "r", encoding="utf-8") as json_file:
        data = json.load(json_file)

    users = data["users"]
    for user in users:
        if user["user_name"] == user_name:
            salt = user["salt"]
            stored_hash = user["password_hash"]
            input_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest() 
            if input_hash == stored_hash:
                return True
    return False

