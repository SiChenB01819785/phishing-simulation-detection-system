import os

# Define labels manually (same as evaluation.py)
labels = {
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
    "email11.txt": 0,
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

# Count samples
total_samples = len(labels)
phishing_count = sum(labels.values())
benign_count = total_samples - phishing_count

print("=== Experimental Dataset Summary ===")
print(f"Total Emails: {total_samples}")
print(f"Phishing Samples: {phishing_count}")
print(f"Benign Samples: {benign_count}")
print(f"Phishing Ratio: {round(phishing_count/total_samples,2)}")

print("\nSample Files:")
for i, filename in enumerate(labels.keys()):
    if i < 5:
        print(" -", filename)