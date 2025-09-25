#!/usr/bin/env python3
import re

def check_password_strength(password):
    strength = 0
    feedback = []

    # Criteria checks
    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("Include at least one number.")

    if re.search(r"[@$!%*?&]", password):
        strength += 1
    else:
        feedback.append("Include at least one special character (@, $, !, %, *, ?, &).")

    # Final strength evaluation
    if strength <= 2:
        verdict = "Weak"
    elif strength == 3 or strength == 4:
        verdict = "Moderate"
    else:
        verdict = "Strong"

    return verdict, feedback


if __name__ == "__main__":
    password = input("Enter your password: ")
    verdict, feedback = check_password_strength(password)

    print(f"\nPassword Strength: {verdict}")
    if feedback:
        print("Suggestions to improve:")
        for tip in feedback:
            print(f"- {tip}")