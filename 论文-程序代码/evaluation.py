# evaluation.py

import os
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score
import matplotlib.pyplot as plt
from rule_detection import detect_phishing

# -------------------------------
# Expanded Realistic Test Dataset
# -------------------------------

test_emails = {
    "email1.txt": 1,
    "email2.txt": 0,
    "email3.txt": 1,
    "email4.txt": 0,
    "email5.txt": 1,
    "email6.txt": 0,
    "email7.txt": 1,
    "email8.txt": 0,
    "email9.txt": 1,
    "email10.txt": 0,
    "email11.txt": 0,   # borderline benign
    "email12.txt": 1,
    "email13.txt": 0,
    "email14.txt": 1,
    "email15.txt": 0,
    "email16.txt": 1,
    "email17.txt": 0,
    "email18.txt": 1,
    "email19.txt": 0,
    "email20.txt": 1,
}

sample_contents = {
    "email1.txt": "Urgent verify your account immediately http://secure-company-login-verification.com",
    "email2.txt": "Team meeting tomorrow at 10am.",
    "email3.txt": "Password reset required http://authentication-alert.com",
    "email4.txt": "Lunch menu updated for this week.",
    "email5.txt": "Invoice payment needed account suspension warning http://billing-confirmation.com",
    "email6.txt": "Reminder: submit project draft.",
    "email7.txt": "Click the link to confirm your account http://account-update-security-check.com",
    "email8.txt": "Happy birthday celebration invitation.",
    "email9.txt": "Verify your account urgently http://secure-company-login-verification.com",
    "email10.txt": "Quarterly financial report attached.",
    "email11.txt": "Urgent meeting verification needed.",  # may cause false positive
    "email12.txt": "Account suspension notice http://billing-confirmation.com",
    "email13.txt": "Project deadline reminder.",
    "email14.txt": "Please verify information at http://authentication-alert.com",
    "email15.txt": "Team building event details.",
    "email16.txt": "Important security alert http://secure-company-login-verification.com",
    "email17.txt": "Policy update discussion.",
    "email18.txt": "Password reset confirmation http://account-update-security-check.com",
    "email19.txt": "Office relocation notice.",
    "email20.txt": "Verify credentials to avoid suspension http://billing-confirmation.com",
}

# Write sample emails to files
for filename, content in sample_contents.items():
    with open(filename, "w") as f:
        f.write(content)

# -------------------------------
# Run Detection
# -------------------------------

true_labels = []
predictions = []

for filename, label in test_emails.items():
    with open(filename, "r") as f:
        content = f.read()

    prediction = detect_phishing(content)

    true_labels.append(label)
    predictions.append(prediction)

# -------------------------------
# Metrics Calculation
# -------------------------------

accuracy = accuracy_score(true_labels, predictions)
precision = precision_score(true_labels, predictions)
recall = recall_score(true_labels, predictions)

cm = confusion_matrix(true_labels, predictions)

print("\n--- Evaluation Results ---")
print("Accuracy:", round(accuracy, 3))
print("Precision:", round(precision, 3))
print("Recall:", round(recall, 3))
print("Confusion Matrix:\n", cm)

# -------------------------------
# Plot Confusion Matrix
# -------------------------------

plt.figure(figsize=(5,5))
plt.imshow(cm)
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

for i in range(len(cm)):
    for j in range(len(cm)):
        plt.text(j, i, cm[i][j], ha="center", va="center")

plt.colorbar()
plt.savefig("optimized_confusion_matrix.png", dpi=300, bbox_inches='tight')
plt.show()

print("\nConfusion matrix saved as optimized_confusion_matrix.png")

