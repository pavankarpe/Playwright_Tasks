# Testing variable names

# 1. user_name - VALID ✓
user_name = "test_user"
print("user_name:", user_name)

# 2. 2username - INVALID ✗
# 2username = "test"  # SyntaxError: invalid decimal literal
# Reason: Cannot start with a number

# 3. login-status - INVALID ✗
# login-status = True  # SyntaxError: invalid syntax
# Reason: Hyphens (-) are not allowed, they're treated as minus operator

# 4. password1 - VALID ✓
password1 = "pass123"
print("password1:", password1)

# 5. for - INVALID ✗
# for = "value"  # SyntaxError: invalid syntax
# Reason: 'for' is a reserved keyword in Python