# Input Email List
emails = [
    "mrunal@gmail.com",
    "test.user@yahoo.in",
    "invalidemail.com",
    "noatsymbol.com",
    "wrong@domain",
    " space@gmail.com",
    "user@.com",
    "admin123@company.org",
    "qa_team@automation.net",
    "test@domain.c"
]

# Step 1: Create Empty Lists
valid_emails = []
invalid_emails = []

# Step 2: Loop Through Email List
for email in emails:

    # Step 3: Apply Validation Logic
    if (
            email.count("@") == 1 and
            " " not in email and
            email.index("@") > 0 and
            "." in email.split("@")[1] and
            len(email.split(".")[-1]) >= 2
    ):
        valid_emails.append(email)
    else:
        invalid_emails.append(email)

# Printing Results
print("\nValid Emails:")
for i, email in enumerate(valid_emails, 1):
    print(f"{i}. {email}")

print("\nInvalid Emails:")
for i, email in enumerate(invalid_emails, 1):
    print(f"{i}. {email}")

print("\nTotal Emails Checked:", len(emails))
print("Valid Count:", len(valid_emails))
print("Invalid Count:", len(invalid_emails))