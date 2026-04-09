#Task 2 — Password Strength Checker

import re

def check_password_strength(password):
    strength = 0
    suggestions = []

    # Length Check
    if len(password) >= 10:
        strength += 2
    elif len(password) >= 6:
        strength += 1
    else:
        suggestions.append("Make your password at least 6 characters long.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Digit Check
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        suggestions.append("Add at least one number.")

    # Special character check
    if re.search(r"[@_!#$%^&*()<>?/|}{~:]", password):
        strength += 1
    else:
        suggestions.append("Add at least one special character.")

    # Classify result
    if strength <= 2:
        result = "Weak"
    elif 3 <= strength <= 4:
        result = "Medium"
    else:
        result = "Strong"

    return result, suggestions


password = input("Enter your password: ")
strength, suggestions = check_password_strength(password)

print("\nPassword Strength:", strength)

if suggestions:
    print("Suggestions:")
    for s in suggestions:
        print("-", s)
else:
    print("Your password is strong!")