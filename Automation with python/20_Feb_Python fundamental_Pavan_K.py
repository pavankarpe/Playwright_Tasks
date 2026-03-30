'''def login_validation():
    correct_username = "admin"
    correct_password = "admin123"
    attempts = 3

    while attempts > 0:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username == correct_username and password == correct_password:
            print("Login Successful")
            return
        else:
            attempts -= 1
            print(f"Invalid credentials. Attempts left: {attempts}")

    print("Account Locked")


# Function call
login_validation()'''
#======================================================================================================================

emails = ["test@gmail.com", "qa@gmail.com", "test@gmail.com"]

# Remove duplicates using set
unique_emails = list(set(emails))

# Sort the list
unique_emails.sort()

print("Sorted unique emails:")
for email in unique_emails:
    print(email)
#======================================================================================================================

response = {
    "status": 200,
    "message": "success",
    "data": {
        "id": 101,
        "name": "pavan"
    }
}

if response.get("status") == 200 and "id" in response.get("data", {}):
    print("API Test Passed")
else:
    print("API Test Failed")