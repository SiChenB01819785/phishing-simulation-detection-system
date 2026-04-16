# ml_evaluation.py

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# -------------------------------
# Dataset (same 20 samples)
# -------------------------------

emails = [
    "Urgent verify your account immediately http://secure-company-login-verification.com",
    "Team meeting tomorrow at 10am.",
    "Password reset required http://authentication-alert.com",
    "Lunch menu updated for this week.",
    "Invoice payment needed account suspension warning http://billing-confirmation.com",
    "Reminder: submit project draft.",
    "Click the link to confirm your account http://account-update-security-check.com",
    "Happy birthday celebration invitation.",
    "Verify your account urgently http://secure-company-login-verification.com",
    "Quarterly financial report attached.",
    "Urgent meeting verification needed.",
    "Account suspension notice http://billing-confirmation.com",
    "Project deadline reminder.",
    "Please verify information at http://authentication-alert.com",
    "Team building event details.",
    "Important security alert http://secure-company-login-verification.com",
    "Policy update discussion.",
    "Password reset confirmation http://account-update-security-check.com",
    "Office relocation notice.",
    "Verify credentials to avoid suspension http://billing-confirmation.com",
]

labels = [
    1,0,1,0,1,0,1,0,1,0,
    0,1,0,1,0,1,0,1,0,1
]

# -------------------------------
# Train-Test Split
# -------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    emails, labels, test_size=0.3, random_state=42
)

# -------------------------------
# TF-IDF Vectorization
# -------------------------------

vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# -------------------------------
# Logistic Regression Model
# -------------------------------

model = LogisticRegression()
model.fit(X_train_vec, y_train)

predictions = model.predict(X_test_vec)

# -------------------------------
# Metrics
# -------------------------------

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)
cm = confusion_matrix(y_test, predictions)

print("\n--- ML Model Evaluation ---")
print("Accuracy:", round(accuracy,3))
print("Precision:", round(precision,3))
print("Recall:", round(recall,3))
print("Confusion Matrix:\n", cm)

# -------------------------------
# Plot Confusion Matrix
# -------------------------------

plt.figure(figsize=(5,5))
plt.imshow(cm)
plt.title("ML Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

for i in range(len(cm)):
    for j in range(len(cm)):
        plt.text(j, i, cm[i][j], ha="center", va="center")

plt.colorbar()
plt.savefig("ml_confusion_matrix.png", dpi=300, bbox_inches='tight')
plt.show()

print("\nML confusion matrix saved as ml_confusion_matrix.png")