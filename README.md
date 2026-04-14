##This project is part of my Cybersecurity Internship where I developed a Python-based Password Strength Checker to analyze the security level of a user-entered password.

The tool checks for password complexity parameters and classifies the password as Weak, Medium, or Strong, along with personalized improvement suggestions.

📌 Features

✔ Checks password length
✔ Checks for uppercase letters
✔ Checks for lowercase letters
✔ Checks for numbers
✔ Checks for special characters
✔ Generates suggestions to strengthen the password
✔ Classifies strength as:

Weak
Medium
Strong
🛠 Technologies Used
Python 3
Regex (re module)
VS Code
Terminal / Command Prompt
📂 Project Structure
├── password_checker.py
├── README.md
└── screenshots/
      ├── weak_password_result.png
      ├── medium_password_result.png
      └── strong_password_result.png

(Screenshots folder is optional)

📜 Code Snippet
import re

def check_password_strength(password):
    strength = 0
    suggestions = []

    if len(password) >= 10:
        strength += 2
    elif len(password) >= 6:
        strength += 1
    else:
        suggestions.append("Make your password at least 6 characters long.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        suggestions.append("Add at least one number.")

    if re.search(r"[@_!#$%^&*()<>?/|}{~:]", password):
        strength += 1
    else:
        suggestions.append("Add at least one special character.")

    if strength <= 2:
        result = "Weak"
    elif 3 <= strength <= 4:
        result = "Medium"
    else:
        result = "Strong"

    return result, suggestions
🚀 How to Run the Program
Install Python 3+
Open VS Code or your terminal
Run:
python password_checker.py
Enter any password and see your results.
🧪 Sample Output

Input: hima18
Output: Weak
Suggestions: Add uppercase, special symbol, increase length

📘 What I Learned
Basics of password security
Importance of strong authentication
Python scripting for cybersecurity
How password policies are designed
Using regex for pattern matching
