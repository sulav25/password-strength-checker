# Password Strength Checker
# This script checks the strength of a password based on length,
# numbers, and special characters. It helps users create stronger passwords.

# Function
def check_password(password):

    score = 0

    # Conditional checks
    if len(password) >= 8:
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    special_chars = ["!", "@", "#", "$", "%", "&"]
    if any(char in special_chars for char in password):
        score += 1

    if any(char.isupper() for char in password):
    score += 1

    return score

print("Welcome to the Password Strength Checker")

# Input
password = input("Enter a password to check: ")

# Data structure
strength_levels = ["Weak", "Medium", "Strong"]

# Run function
score = check_password(password)

# Output result
print("\n===== Password Strength Result =====")

if score == 0:
    print("Weak password")

elif score == 1:
    print("Weak password")

elif score == 2:
    print("Medium password")

else:
    print("Strong password")