# If Statment
print(f"\nIf statment example: ")
marks = 65
if marks >= 60:
    print("Result : First Class")
#----------------------------------------------------------

#If -else statement
print(f"\nIf else statement example: ")
marks = 35
if marks >=40:
    print("Result : Pass")
else:
    print("Result : Fail")
#------------------------------------------------------------

#If-elif-else statement
print(f"\nIf elif else statement example: ")
marks = 65

if marks >= 75:
    print("Result: Distinction")
elif marks >= 60:
    print("Result: First Class")
elif marks >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")
#---------------------------------------------------------------

#Nested if statement
print(f"\nNested if statement example: ")
username = "pavan"
password = "Pavan@123"

if username == "pavan":
    if password == "Pavan@123":
        print("Login Successful")
    else:
        print("Invalid Password")
else:
    print("Invalid Username")
#------------------------------------------------------------------

#Comparison operator
print(f"\nEqual operator examples: ")
#Comparision Operator
#Equal operator - (x == y)
print(f"\nEqual operator examples: ")
x = 5
y = 3
# Print
print("x==y =", x==y)
#------------------------------------------------------------------

#Not equal operator
print(f"\nNot equal operator examples: ")
x = 5
y = 3
#Print
print("x!=y =", x!=y)
#--------------------------------------------------------------------

#Greater than operator - (x>y)
print(f"\nGreater than operator examples: ")
x = 5
y = 3
#Print
print("x>y =", x>y)
#---------------------------------------------------------------------

#Less than Operator - (x<y)
print(f"\nLess than operator examples: ")
x = 5
y = 3
#Print
print("x<y =", x<y)
#---------------------------------------------------------------------

#Logical Operator
# AND Operator
print(f"\nAND operator examples: ")
x = 5
# Print
print(x>0 and x<10)
print(x<5 or x>10)
print(not(x>3 and x<10))
#---------------------------Topic 1 completed -----------------

#Print() statement
print(f"\nPrint() examples: ")
username = "admin"
print(username)
#----------------------------------------------------------------

#F-string(f"{variable}
print(f"\nf-string variable examples: ") #\n means new line

username = "admin"
status = "PASS"

print(f"Username : {username}") # f stands for formatting string
print(f"Status   : {status}")
#-----------------------------------------------------------------

#Formatting Output like Test Execution
print(f"\nformatting output like test execution examples: ")
test_case_name = "Verify Login Functionality"
username = "admin"
password = "Admin@123"
status = "PASS"

print("Test Case Name   :", test_case_name)
print("Username Entered :", username)
print("Password Entered :", password)
print("Status           :", status)
#-------------------------------------------------------------------

#Task 1: Login Test Case Validation
# Test Data
print(f"\nLogin Test Case Validation examples: ")

username = "admin"
password = "Admin@123"

# Test Case Execution
print("Test Case Name   : Verify Login Functionality")
print(f"Username Entered : {username}")
print(f"Password Entered : {password}")

if username == "admin" and password == "Admin@123":
    print("Result           : Login Successful")
    print("Status           : PASS")
else:
    print("Result           : Login Failed")
    print("Status           : FAIL")
#--------------------------------------------------------------------------

# Tssk 2: Signup from validation
print(f"\nSignup Validation examples: ")
# Test Data
full_name = "Mrunal"
email = "mrunal@test.com"
mobile_number = "9876543210"

# Test Case Execution
print("Test Case Name   : Verify Signup Validation")
print(f"Name             : {full_name}")
print(f"Email            : {email}")
print(f"Mobile Number    : {mobile_number}")

if full_name == "":
    print("Validation Result: Name should not be empty")
    print("Status           : FAIL")

elif "@" not in email:
    print("Validation Result: Invalid email format")
    print("Status           : FAIL")

elif len(mobile_number) != 10:
    print("Validation Result: Mobile number must be 10 digits")
    print("Status           : FAIL")

else:
    print("Validation Result: All fields are valid")
    print("Status           : PASS")
#--------------------------------------------------------------------

#Task 3: Expected Vs Actual result comparison
print(f"\nExpected Vs Actual result examples: ")

# Test Data
test_case_name = "Verify Password Reset"
expected_result = "Reset link sent"
actual_result = "Reset link sent"

# Test Case Execution
print(f"Test Case Name   : {test_case_name}")
print(f"Expected Result : {expected_result}")
print(f"Actual Result   : {actual_result}")

if expected_result == actual_result:
    print("Final Status    : PASS")
else:
    print("Final Status    : FAIL")
#-------------------------------------------------------------------

#Task 4: Marks Evaluation logic
print(f"\nExpected Vs Actual result examples: ")

# Test Data
marks = 72

# Result Evaluation
print("Marks Obtained   :", marks)

if marks >= 75:
    print("Result           : Distinction")
elif marks >= 60:
    print("Result           : First Class")
elif marks >= 40:
    print("Result           : Pass")
else:
    print("Result           : Fail")
#---------------------------------End_Of_Task------------------
