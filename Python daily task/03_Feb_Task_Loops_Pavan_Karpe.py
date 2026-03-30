#In this file we can learn about For loops, While loops
#Using for loop for multiple actions repeated

#Task 1: Basic Loop Understanding
print(f"\nTo print numbers 1 to 10: ")
for i in range(1,11): # A loop is used here because we want to print numbers from 1 to 10
    print(i)           # without writing print() again and again. The loop runs the same
#-----------------------------------------------------------------------------------------

#Task 2: Loop Through Test Cases
print(f"\nLoop through test cases: ")
#List of testcases
test_cases = ["Login", "Signup", "Search", "Logout"]
#Loop through each test case and print execution message
for test in test_cases:
    print(f"Executing {test} Test Case")
#------------------------------------------------------------------------------------------

#Task 3: Test Case IDs
print(f"\nTestcase Id's from TC_001 to TC_005: ")
for i in range (1,6):     # Range from 001 to 005
    print(f"TC_{i:03}")   # 03 is for three digit
#-------------------------------------------------------------------------------------------
#--------------------------------------While loop-------------------------------------------

#Task 4: While loop practice
print(f"\nWhile loop practice: ")
#Initialize execution count will be
execution_count = 1

#while loop run t times
while execution_count <= 5:
    print(f"Test Execution Count : {execution_count}")
    execution_count = execution_count + 1
#--------------------------------------------------------------------------------------------

#Task 5: Retry Logic (While Loop)
print(f"\nRetry Logic While: ")
# Initial test status and retry count
test_status = "FAIL"
retry_count = 1
max_retries = 3

# Retry logic
while test_status != "PASS" and retry_count <= max_retries:
    print(f"Retry Attempt : {retry_count}")

    # Simulating test execution
    if retry_count == 3:
        test_status = "PASS"   # Test passes on 3rd attempt
    else:
        test_status = "FAIL"

    retry_count += 1

print("Final Test Status :", test_status)
#------------------------------------------------------------------------------------------------

#Task 6: Skip a Test Case
print("skip a Test Case :", )
# List of test cases
test_cases = ["Login test", "Search test", "Payment test", "Logout test"]

# Loop through test cases
for test in test_cases:
    if test == "Payment test":
        continue   # Skip Payment test case

    print(f"Executing {test}")
#-------------------------------------------------------------------------------------------------

#Task 7: Stop Execution on Critical Issue
print(f"\nStop Execution on Critical Issue: ")
# List of test cases / execution steps
test_cases = ["Login test", "Search test", "Critical Bug", "Payment test", "Logout test"]

# Loop through test cases
for test in test_cases:
    if test == "Critical Bug":
        print("Critical issue found! Stopping test execution.")
        break   # Stop execution immediately

    print(f"Executing {test}")
#--------------------------------------------------------------------------------------------------

#Task 8: Real-Time Automation Scenario
print(f"\nTask 8: Real-Time Automation Scenario")
# List of browsers for cross-browser testing
browsers = ["Chrome", "Firefox", "Edge"]

# Loop to execute tests on each browser
for browser in browsers:
    print(f"Executing test cases on {browser} browser")
#----------------------------------------------------------------------------------------------------