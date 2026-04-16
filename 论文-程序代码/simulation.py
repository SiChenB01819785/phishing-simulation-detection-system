# simulation.py

import random
import logging
import datetime
import os

# -------------------------------
# Configuration
# -------------------------------

ATTACK_TEMPLATES = {
    "credential_harvest": {
        "subject": "Urgent - Verify Your Account",
        "body": """
Dear {user},

We have detected unusual activity on your account.
Please verify your account immediately by clicking the secure link below:

{url}

Failure to act may result in account suspension.

Security Team
"""
    },
    "invoice_scam": {
        "subject": "Invoice Payment Required",
        "body": """
Dear {user},

Please review the attached invoice and complete the payment within 24 hours.

You can access the invoice here:

{url}

Accounts Department
"""
    },
    "password_reset": {
        "subject": "Password Reset Request",
        "body": """
Dear {user},

A password reset request has been received.
If this was not you, please secure your account immediately:

{url}

IT Support
"""
    }
}

PHISHING_URLS = [
    "http://secure-company-login-verification.com",
    "http://account-update-security-check.com",
    "http://enterprise-authentication-alert.com",
    "http://billing-confirmation-secure.com"
]

OUTPUT_FOLDER = "generated_emails"
LOG_FILE = "simulation_log.txt"

# -------------------------------
# Logging Setup
# -------------------------------

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -------------------------------
# Email Generation Function
# -------------------------------

def generate_phishing_email(user_name, attack_type):
    if attack_type not in ATTACK_TEMPLATES:
        raise ValueError("Invalid attack type selected.")

    template = ATTACK_TEMPLATES[attack_type]
    selected_url = random.choice(PHISHING_URLS)

    subject = template["subject"]
    body = template["body"].format(user=user_name, url=selected_url)

    email_content = f"Subject: {subject}\n\n{body}"

    logging.info(f"Generated {attack_type} phishing email for {user_name}")

    return email_content


# -------------------------------
# Save Email to File
# -------------------------------

def save_email_to_file(user_name, email_content):
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{OUTPUT_FOLDER}/phishing_{user_name}_{timestamp}.txt"

    with open(filename, "w") as file:
        file.write(email_content)

    logging.info(f"Saved phishing email to {filename}")
    print(f"Phishing email saved: {filename}")


# -------------------------------
# Bulk Simulation Function
# -------------------------------

def run_simulation(user_list, attack_type):
    print("Starting phishing simulation...\n")

    for user in user_list:
        email = generate_phishing_email(user, attack_type)
        save_email_to_file(user, email)

    print("\nSimulation completed successfully.")


# -------------------------------
# Main Execution
# -------------------------------

if __name__ == "__main__":
    test_users = ["alice", "bob", "charlie", "david"]
    selected_attack = "credential_harvest"  # Change scenario here

    run_simulation(test_users, selected_attack)