import re

def analyze_password_strength(password):
    score = 0
    feedback = []
    length = len(password)
    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1
        feedback.append("Reach 12 characters or more and get one more point.")
    else:
        feedback.append("Too short. At least 8 charaters")
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number")
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Special characters get one more score")
    common_patterns = ["123", "abc", "password", "qwerty", "admin", "asdfgh", "zxcvbn", "qazwsx", "lmnop", "poiuy", '0987']
    if any(pattern in password.lower() for pattern in common_patterns):
        score -= 1
        feedback.append("password contains a common pattern")
    if score >= 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Not Bad"
    else:
        strength = "Weak"
    return {
        "score": max(0, score),
        "strength": strength,
        "feedback": feedback
    }