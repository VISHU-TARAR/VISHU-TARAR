import re
import math

# Function to calculate entropy (strength of randomness)
def calculate_entropy(password: str) -> float:
    pool = 0
    if re.search(r"[a-z]", password):  # lowercase
        pool += 26
    if re.search(r"[A-Z]", password):  # uppercase
        pool += 26
    if re.search(r"\d", password):  # digits
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):  # special chars
        pool += 32
    
    if pool == 0:
        return 0
    
    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


# Function to check password strength
def check_password_strength(password: str) -> str:
    length = len(password)
    entropy = calculate_entropy(password)

    # Basic rules
    if length < 6:
        return f"Weak ❌ (Too short) | Entropy: {entropy} bits"
    elif entropy < 28:
        return f"Weak ❌ | Entropy: {entropy} bits"
    elif 28 <= entropy < 50:
        return f"Moderate ⚠️ | Entropy: {entropy} bits"
    else:
        return f"Strong ✅ | Entropy: {entropy} bits"


# Suggestion function
def suggest_improvements(password: str) -> list:
    suggestions = []
    if not re.search(r"[a-z]", password):
        suggestions.append("Add lowercase letters")
    if not re.search(r"[A-Z]", password):
        suggestions.append("Add uppercase letters")
    if not re.search(r"\d", password):
        suggestions.append("Add numbers")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        suggestions.append("Add special characters")
    if len(password) < 10:
        suggestions.append("Make it at least 10 characters long")
    return suggestions


# Driver code
if __name__ == "__main__":
    print("🔐 Password Strength Checker")
    pwd = input("Enter your password: ")

    strength = check_password_strength(pwd)
    print("\nPassword Strength:", strength)

    improvements = suggest_improvements(pwd)
    if improvements:
        print("\nSuggestions to improve:")
        for s in improvements:
            print("✔", s)
    else:
        print("\n✅ Your password is very strong!")
