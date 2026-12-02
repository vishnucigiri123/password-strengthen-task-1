import re


def check_password_strength(password: str) -> dict:
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ recommended).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\[\]~`]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., !, @, #, $).")

    if re.search(r"(.)\1{2,}", password):
        score = max(0, score - 1)
        feedback.append("Avoid repeating the same character 3 or more times in a row.")

    if score >= 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return {
        "strength": strength,
        "score": f"{score}/6",
        "feedback": feedback,
    }


def main():
    password = input("Enter a password to check its strength: ")
    result = check_password_strength(password)

    print(f"\nPassword Strength: {result['strength']} ({result['score']})")
    if result["feedback"]:
        print("Suggestions to improve:")
        for tip in result["feedback"]:
            print(f"- {tip}")
    else:
        print("Great job! Your password meets all strength checks.")


if __name__ == "__main__":
    main()
