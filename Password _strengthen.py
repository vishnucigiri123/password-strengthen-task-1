import re

def check_password_strength(password):
    # Criteria definitions
    length_criteria = len(password) >= 8
    uppercase_criteria = any(c.isupper() for c in password)
    lowercase_criteria = any(c.islower() for c in password)
    number_criteria = any(c.isdigit() for c in password)
    special_criteria = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>_+\-\[\]\\/;`~]", password))

    # Assessment scoring (out of 5 points)
    score = sum([length_criteria, uppercase_criteria, lowercase_criteria, number_criteria, special_criteria])
    
    # Classifying based on score
    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
         strength = "Medium"
    elif score >= 1:
        strength = "Weak"
    else:
        strength = "Extremely Weak"

    # Collecting feedback
    feedback = []
    if not length_criteria:
         feedback.append("- Ensure it contains at least 8 characters.")
    if not uppercase_criteria:
         feedback.append("- Add at least one uppercase letter (A-Z).")
    if not lowercase_criteria:
         feedback.append("- Add at least one lowercase letter (a-z).")
    if not number_criteria:
         feedback.append("- Add at least one number (0-9).")
    if not special_criteria:
         feedback.append("- Include at least one special character (e.g., !, @, #, $, %).")

    # Output results
    print("\n" + "="*35)
    print(f"Password Evaluated: {password}")
    print(f"Strength Status   : {strength.upper()} ({score}/5 criteria met)")
    print("="*35)
    
    if feedback:
        print("\nSuggestions to improve security:")
        for tip in feedback:
            print(tip)
    else:
        print("\nExcellent! Your password meets all security criteria.")
    print("="*35)

if __name__ == "__main__":
    print("--- Password Strength Checker ---")
    user_password = input("Enter a password to evaluate: ").strip()
    if user_password:
        check_password_strength(user_password)
    else:
        print("Password cannot be empty.")
