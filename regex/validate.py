import re

email = input("what's your email?").strip()

if re.search(r"^[a-zA-Z0-9_\.]+@(\w+\.)?\w+\.com$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")