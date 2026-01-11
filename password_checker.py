import re

password = input("Enter your password: ")
score = 0

# Rule 1: Length check
if len(password) >= 8:
    score += 1

# Rule 2: Uppercase letter
if re.search(r"[A-Z]", password):
    score += 1

# Rule 3: Lowercase letter
if re.search(r"[a-z]", password):
    score += 1

# Rule 4: Digit
if re.search(r"[0-9]", password):
    score += 1

# Rule 5: Special character
if re.search(r"[!@#$%^&*()_+=\-]", password):
    score += 1

# Determine strength
if score <= 2:
    strength = "Weak"
elif score == 3 or score == 4:
    strength = "Medium"
else:
    strength = "Strong"

# Output result
print("\nPassword Strength:", strength)
print("Score:", score, "/5")

# Suggestions
if strength != "Strong":
    print("\nSuggestions to improve your password:")
    if len(password) < 8:
        print("- Use at least 8 characters")
    if not re.search(r"[A-Z]", password):
        print("- Add uppercase letters")
    if not re.search(r"[a-z]", password):
        print("- Add lowercase letters")
    if not re.search(r"[0-9]", password):
        print("- Add numbers")
    if not re.search(r"[!@#$%^&*()_+=\-]", password):
        print("- Add special characters")
