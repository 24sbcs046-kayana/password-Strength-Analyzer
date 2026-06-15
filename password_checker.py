import re
import random
import string

def check_password_strength(password):
    score = 0
    feedback = []
    
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters. 12+ is better.")
    
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")
        
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")
        
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers")
        
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special symbols like !@#$")
    
    common_passwords = ["123456", "password", "qwerty", "admin", "12345678"]
    if password.lower() in common_passwords:
        score = 0
        feedback.append("This is a very common password. Avoid it.")
    
    if score >= 6:
        rating = "Strong"
    elif score >= 4:
        rating = "Medium"
    else:
        rating = "Weak"
        
    return rating, score, feedback

def suggest_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

print("=== Password Strength Analyzer ===")
user_password = input("Enter password to check: ")

rating, score, feedback = check_password_strength(user_password)

print(f"\nStrength: {rating} | Score: {score}/6")
if feedback:
    print("Suggestions to improve:")
    for tip in feedback:
        print(f"- {tip}")
else:
    print("Your password looks good!")

print(f"\nSuggested strong password: {suggest_password()}")