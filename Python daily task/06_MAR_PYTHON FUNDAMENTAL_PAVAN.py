# ============================================================
# Task 1 – Input Validation Script
# Validates username length and password strength
# ============================================================

def validate_username(username):
    """Check if username meets the minimum length requirement."""

    if len(username) < 5:
        return False,                             "Username must be at least 5 characters long."
    return True, ""


def validate_password(password):
    """Check if password has uppercase, number, and minimum length."""

    if len(password) < 8:
        return False,                              "Password must be at least 8 characters long."

    has_uppercase = any(char.isupper() for char in password)
    if not has_uppercase:
        return False,                               "Password must contain at least 1 uppercase letter."

    has_number = any(char.isdigit() for char in password)
    if not has_number:
        return False,                               "Password must contain at least 1 number."

    return True, ""


def validate_login(username, password):
    """Validate both username and password together."""
    username_valid, username_error = validate_username(username)
    if not username_valid:
        return False, username_error

    password_valid, password_error = validate_password(password)
    if not password_valid:
        return False, password_error

    return True, "Login details are valid"


# ──────────────────────────────
# Main Program
# ──────────────────────────────
print("=" * 40)
print("       LOGIN VALIDATION SYSTEM")
print("=" * 40)

username = input("Enter Username: ").strip()
password = input("Enter Password: ").strip()

is_valid, message = validate_login(username, password)
print("\nResult:", message)

#=======================================================================================================================

# ============================================================
# Task 2 – Even and Odd Number Analyzer
# Accepts 10 numbers, separates even/odd, calculates sums
# ============================================================

numbers = []

print("=" * 40)
print("       EVEN & ODD NUMBER ANALYZER")
print("=" * 40)
print("Enter 10 numbers one by one:\n")

# Step 1: Accept 10 numbers from user
for i in range(1, 11):
    while True:
        try:
            num = int(input(f"Enter number {i}: "))
            numbers.append(num)
            break
        except ValueError:
            print("  ⚠ Invalid input! Please enter a whole number.")

# Step 2: Separate even and odd numbers
even_numbers = [n for n in numbers if n % 2 == 0]
odd_numbers  = [n for n in numbers if n % 2 != 0]

# Step 3: Calculate sums
sum_even = sum(even_numbers)
sum_odd  = sum(odd_numbers)

# Step 4: Print results
print("\n" + "=" * 40)
print("           ANALYSIS RESULTS")
print("=" * 40)
print(f"Total Numbers : {len(numbers)}")
print(f"Even Numbers  : {even_numbers}")
print(f"Odd Numbers   : {odd_numbers}")
print(f"Sum of Evens  : {sum_even}")
print(f"Sum of Odds   : {sum_odd}")
print("=" * 40)

#=======================================================================================================================

# ============================================================
# Task 3 – Login Attempt Simulation
# User gets 3 attempts before account is locked
# ============================================================

# Correct credentials
CORRECT_USERNAME = "admin"
CORRECT_PASSWORD = "admin123"
MAX_ATTEMPTS = 3

print("=" * 40)
print("       LOGIN ATTEMPT SIMULATION")
print("=" * 40)

attempt_count = 0  # Counter to track number of attempts
login_successful = False

# Loop runs until max attempts are used or login succeeds
while attempt_count < MAX_ATTEMPTS:
    attempt_count += 1
    print(f"\nAttempt {attempt_count} of {MAX_ATTEMPTS}")

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    # Check credentials
    if username == CORRECT_USERNAME and password == CORRECT_PASSWORD:
        login_successful = True
        break  # Exit loop on success
    else:
        remaining = MAX_ATTEMPTS - attempt_count
        if remaining > 0:
            print(f"  ✗ Incorrect credentials. {remaining} attempt(s) remaining.")
        else:
            print("  ✗ Incorrect credentials.")

# Final output based on result
print("\n" + "=" * 40)
if login_successful:
    print("  ✔ Login Successful! Welcome, admin.")
else:
    print("  🔒 Account Locked! Too many failed attempts.")
print("=" * 40)

#=======================================================================================================================

# ============================================================
# Task 4 – Website Response Time Analyzer
# Analyzes a list of response times using list/loop/min/max
# ============================================================

# Given response times (in milliseconds)
response_times = [120, 200, 150, 90, 300, 250]

print("=" * 40)
print("    WEBSITE RESPONSE TIME ANALYZER")
print("=" * 40)
print(f"Response Times (ms): {response_times}\n")

# 1. Fastest response – using min()
fastest = min(response_times)

# 2. Slowest response – using max()
slowest = max(response_times)

# 3. Average response time – sum divided by count
average = sum(response_times) / len(response_times)

# 4. Responses greater than 200ms – using a loop/list comprehension
slow_responses = [t for t in response_times if t > 200]

# Print results
print(f"Fastest Response  : {fastest} ms")
print(f"Slowest Response  : {slowest} ms")
print(f"Average Response  : {average:.0f} ms")
print(f"Slow Responses    : {slow_responses}  (> 200ms)")
print("=" * 40)

#=======================================================================================================================

# ============================================================
# Task 5 – Duplicate Data Finder
# Finds duplicate entries in a list using set + loops
# ============================================================

# Given user list
users = ["admin", "qa", "dev", "admin", "tester", "qa"]

print("=" * 40)
print("         DUPLICATE DATA FINDER")
print("=" * 40)
print(f"User List: {users}\n")

# Logic:
# - A 'seen' set tracks items we've already encountered once
# - A 'duplicates' set collects items seen more than once
# - Sets automatically avoid storing the same item twice

seen = set()
duplicates = set()

for user in users:
    if user in seen:
        duplicates.add(user)   # Already seen before → it's a duplicate
    else:
        seen.add(user)         # First time seeing it → mark as seen

# Print results
print("Duplicate Users:")
if duplicates:
    for dup in sorted(duplicates):  # sorted() for consistent output
        print(f"  - {dup}")
else:
    print("  No duplicates found.")

print("=" * 40)

#=======================================================================================================================

# ============================================================
# Task 6 – Email Validator
# Validates email using functions and string methods
# ============================================================

def validate_email(email):
    """
    Validates an email address against 3 rules:
      1. Must contain '@'
      2. Must contain '.com'
      3. Must not contain any spaces
    Returns (bool, message) tuple.
    """
    # Rule 1: Check for '@' symbol
    if "@" not in email:
        return False, "Invalid Email – Missing '@' symbol."

    # Rule 2: Check for '.com'
    if ".com" not in email:
        return False, "Invalid Email – Must contain '.com'."

    # Rule 3: Check for spaces
    if " " in email:
        return False, "Invalid Email – Email must not contain spaces."

    return True, "Valid Email"


# ──────────────────────────────
# Main Program
# ──────────────────────────────
print("=" * 40)
print("          EMAIL VALIDATOR")
print("=" * 40)

# Test with built-in examples
test_emails = ["test@gmail.com", "test gmail.com", "testgmail.com", "invalid @test.com"]

print("\n-- Running Test Cases --")
for email in test_emails:
    is_valid, message = validate_email(email)
    status = "✔" if is_valid else "✗"
    print(f"  {status} '{email}' → {message}")

# Interactive input
print("\n-- Manual Check --")
email_input = input("Enter an email to validate: ").strip()
is_valid, message = validate_email(email_input)
print(f"Result: {message}")
print("=" * 40)

#=======================================================================================================================

# ============================================================
# Task 7 – Dictionary Based User Database
# Uses a dictionary to store and validate user credentials
# ============================================================

# User database: { username: password }
users = {
    "admin": "admin123",
    "qa": "qa123",
    "tester": "test123"
}

print("=" * 40)
print("       USER DATABASE LOGIN SYSTEM")
print("=" * 40)

# Step 1: Ask for username
username = input("Enter Username: ").strip()

# Step 2: Check if user exists in the dictionary
if username in users:
    # Step 3: Ask for password
    password = input("Enter Password: ").strip()

    # Step 4: Validate the password against the stored value
    if users[username] == password:
        print("\n✔ Login Successful! Welcome,", username)
    else:
        print("\n✗ Invalid Credentials – Incorrect password.")
else:
    print(f"\n✗ Invalid Credentials – User '{username}' does not exist.")

print("=" * 40)

#=======================================================================================================================

# ============================================================
# Task 8 – Log File Analyzer (QA Scenario)
# Parses logs and counts/displays ERRORs using string split
# ============================================================

# Given log entries
logs = [
    "INFO: Login successful",
    "ERROR: Page not found",
    "INFO: User logout",
    "ERROR: Timeout",
    "INFO: Dashboard loaded"
]

print("=" * 40)
print("          LOG FILE ANALYZER")
print("=" * 40)

error_messages = []

# Loop through each log entry
for log in logs:
    # Split each log line at ': ' to separate level from message
    # e.g. "ERROR: Page not found" → ["ERROR", "Page not found"]
    parts = log.split(": ", 1)  # maxsplit=1 keeps message intact

    level = parts[0]  # "INFO" or "ERROR"
    message = parts[1]  # The actual message text

    if level == "ERROR":
        error_messages.append(message)

# Print results
print(f"Total Logs   : {len(logs)}")
print(f"Total Errors : {len(error_messages)}")
print("\nErrors:")
for err in error_messages:
    print(f"  - {err}")
print("=" * 40)

#=======================================================================================================================

# ============================================================
# Task 9 – Test Case Status Analyzer
# Analyzes pass/fail results using count() and calculations
# ============================================================

# Given test results
test_results = ["Pass", "Fail", "Pass", "Pass", "Fail", "Pass"]

print("=" * 40)
print("       TEST CASE STATUS ANALYZER")
print("=" * 40)
print(f"Results: {test_results}\n")

# Count using list's built-in count() method
total_tests  = len(test_results)
passed_tests = test_results.count("Pass")
failed_tests = test_results.count("Fail")

# Calculate pass percentage
pass_percentage = (passed_tests / total_tests) * 100

# Print results
print(f"Total Tests  : {total_tests}")
print(f"Passed Tests : {passed_tests}")
print(f"Failed Tests : {failed_tests}")
print(f"Pass %       : {pass_percentage:.0f}%")
print("=" * 40)

# Bonus: simple visual summary
print("\nTest Summary Bar:")
bar = ("✔ " * passed_tests) + ("✗ " * failed_tests)
print(f"  {bar.strip()}")
print("=" * 40)

#=======================================================================================================================