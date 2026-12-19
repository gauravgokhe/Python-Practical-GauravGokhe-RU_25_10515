# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor
# Accept a multi-word paragraph and a candidate password.
# Using string slicing and built-in string methods, generate a
# report showing: word/sentence count, character breakdown
# (uppercase, lowercase, digits, special symbols, spaces),
# palindrome words, reversed words, and a masked preview
# (e.g., email/phone masking). Evaluate the password against
# 5 security rules (length ≥ 10, mixed case, digit, symbol, no
# spaces) and assign a strength score out of 5.

import re

text = input("Enter a paragraph: ")
password = input("Enter a password: ")
words = text.split()
clean_words = [w.strip(".,!?;:()\"'").lower() for w in words]

print("Words:", len(words))
print("Sentences:", len([s for s in re.split(r"[.!?]+(?:\s+|$)", text) if s.strip()]))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", sum(c.isspace() for c in text))
print("Palindrome words:", [w for w in clean_words if w and w == w[::-1]])
print("Reversed words:", " ".join(w[::-1] for w in words))

# Keep only the first and last character of an email/phone-like token.
masked = [w[:1] + "*" * (len(w) - 2) + w[-1:]
          if ("@" in w or any(c.isdigit() for c in w)) and len(w) > 2
          else "*" * len(w) if any(c.isdigit() for c in w) else w for w in words]
print("Masked preview:", " ".join(masked))

rules = {
    "At least 10 characters": len(password) >= 10,
    "Mixed case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains digit": any(c.isdigit() for c in password),
    "Contains symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": not any(c.isspace() for c in password)
}
for rule, passed in rules.items():
    print(rule, ":", "Pass" if passed else "Fail")
print("Strength:", sum(rules.values()), "/ 5")
