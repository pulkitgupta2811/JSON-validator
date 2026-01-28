import json

with open("users.json", "r") as file:
    users = json.load(file)

for user in users:
    errors = []

    email = user.get("email", "")
    age = user.get("age", 0)

    if "@" not in email or "." not in email:
        errors.append("Invalid email format")

    if age <= 0:
        errors.append("Invalid age")

    if errors:
        print(f"User ID {user['id']} failed validation:")
        for error in errors:
            print(f"- {error}")
        print()
