# rule_detection.py

import re

# -------------------------------
# Configuration
# -------------------------------

SUSPICIOUS_KEYWORDS = [
    "verify your account",
    "urgent",
    "click the link",
    "account suspension",
    "password reset",
    "invoice payment"
]

SUSPICIOUS_DOMAINS = [
    "secure-company-login-verification",
    "account-update-security-check",
    "authentication-alert",
    "billing-confirmation"
]

RISK_THRESHOLD = 3  # Score threshold to classify as phishing


# -------------------------------
# Detection Functions
# -------------------------------

def keyword_analysis(email_content):
    score = 0
    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword.lower() in email_content.lower():
            score += 1
    return score


def url_analysis(email_content):
    score = 0
    urls = re.findall(r'(https?://[^\s]+)', email_content)

    for url in urls:
        for domain in SUSPICIOUS_DOMAINS:
            if domain in url:
                score += 2  # Higher weight for suspicious domains

    return score


def detect_phishing(email_content):
    total_score = 0

    keyword_score = keyword_analysis(email_content)
    url_score = url_analysis(email_content)

    total_score = keyword_score + url_score

    print(f"\n--- Detection Analysis ---")
    print(f"Keyword Score: {keyword_score}")
    print(f"URL Score: {url_score}")
    print(f"Total Risk Score: {total_score}")

    if total_score >= RISK_THRESHOLD:
        print("⚠ High Risk: Potential Phishing Email Detected!")
        return 1
    else:
        print("✓ Low Risk: Email appears benign.")
        return 0


# -------------------------------
# Main Execution
# -------------------------------

if __name__ == "__main__":
    with open("phishing_email.txt", "r") as file:
        email_content = file.read()

    detect_phishing(email_content)