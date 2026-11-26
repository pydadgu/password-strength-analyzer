
import re

COMMON_PASSWORDS = {
    "password", "password123", "123456",
    "12345678", "123456789", "admin",
    "qwerty", "letmein", "welcome", "iloveyou"
}

COMMON_WORDS = (
    "password", "qwerty", "admin",
    "letmein", "welcome", "cybersecurity"
)

SEQUENCES = (
    "0123456789",
    "abcdefghijklmnopqrstuvwxyz",
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm"
)


def analyze_password(password):
    score = 0
    suggestions = []
    normalized = password.lower()
    length = len(password)

    # Length analysis
    if length >= 20:
        score += 80
    elif length >= 16:
        score += 70
    elif length >= 12:
        score += 50
    elif length >= 8:
        score += 30

    if length < 15:
        suggestions.append("Aim for at least 15 characters.")

    # Character diversity
    checks = (
        any(c.isupper() for c in password),
        any(c.islower() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() and not c.isspace()
            for c in password)
    )

    score += 5 * sum(checks)

    # Common passwords
    if normalized in COMMON_PASSWORDS:
        score = min(score, 10)
        suggestions.append("Avoid common passwords.")

    # Predictable words
    if any(word in normalized for word in COMMON_WORDS):
        score = min(score, 35)
        suggestions.append("Avoid predictable words.")

    # Repeated patterns
    if re.search(r"(.{1,8})\1{2,}", normalized):
        score = min(score, 35)
        suggestions.append("Avoid repeated patterns.")

    # Predictable sequences
    if any(
        normalized[i:i+4] in seq
        or normalized[i:i+4] in seq[::-1]
        for i in range(length - 3)
        for seq in SEQUENCES
    ):
        score = min(score, 45)
        suggestions.append("Avoid predictable sequences.")

    # Short password protection
    if length < 8:
        score = min(score, 25)

    # Final classification
    if score < 40:
        strength = "WEAK"
    elif score < 70:
        strength = "MEDIUM"
    elif score < 90:
        strength = "STRONG"
    else:
        strength = "VERY STRONG"

    return score, strength, suggestions
