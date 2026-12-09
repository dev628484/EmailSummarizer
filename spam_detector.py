
import re

SPAM_KEYWORDS = {
    "act now": 2,
    "urgent": 1,
    "free money": 3,
    "winner": 2,
    "congratulations": 1,
    "claim your prize": 3,
    "limited time": 1,
    "click here": 1,
    "verify your account": 2,
    "password": 1,
    "bank details": 2,
    "credit card": 1,
    "guaranteed income": 3,
    "make money fast": 3,
    "exclusive offer": 1,
    "you have been selected": 2,
    "account suspended": 2,
    "wire transfer": 2,
    "gift card": 2,
    "processing fee": 2,
    "100% free": 2,
    "risk free": 2,
    "lottery": 3,
    "immediate action": 2,
    "confirm your identity": 2
}


def detect_spam(email_text):
    email_text = email_text.lower()

    detected_keywords = []
    score = 0

    for keyword, weight in SPAM_KEYWORDS.items():
        pattern = r"\b" + re.escape(keyword) + r"\b"

        if re.search(pattern, email_text):
            detected_keywords.append(keyword)
            score += weight

    if score >= 5:
        risk_level = "High"
        classification = "Likely Spam"

    elif score >= 2:
        risk_level = "Medium"
        classification = "Potential Spam"

    else:
        risk_level = "Low"
        classification = "Likely Not Spam"

    return {
        "classification": classification,
        "risk_level": risk_level,
        "score": score,
        "keywords": detected_keywords
    }
