"""Create a new admin user named Nemesis in data/users.json."""

import json
import hashlib
import secrets

with open("data/users.json", "r", encoding="utf-8" ) as json_file:
    users = json.load(json_file) 

salt = secrets.token_hex(16)
password_hash = hashlib.sha256((salt + "Nemesis141").encode("utf-8")).hexdigest()

new_user = {
    "user_name" : "Nemesis",
    "role" : "admin",
    "password_hash" : password_hash,
    "salt" : salt
}

users["users"].append(new_user)

with open("data/users.json", "w", encoding="utf-8" ) as json_file:
    json.dump(users, json_file, indent=4)