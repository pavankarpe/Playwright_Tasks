# Empty list to store test cases
test_cases = []

while True:
    print("\n1. Add Test Case")
    print("2. Remove Test Case")
    print("3. Display All Test Cases")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        test_name = input("Enter test case name: ")
        test_cases.append(test_name)
        print("Test case added successfully.")

    elif choice == "2":
        test_name = input("Enter test case name to remove: ")
        if test_name in test_cases:
            test_cases.remove(test_name)
            print("Test case removed successfully.")
        else:
            print("Test case not found.")

    elif choice == "3":
        if len(test_cases) == 0:
            print("No test cases available.")
        else:
            print("Test Cases:")
            for tc in test_cases:
                print("-", tc)

    elif choice == "4":
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please select 1 to 4.")
#=====================================================================================================================

# Predefined credentials
correct_username = "admin"
correct_password = "admin123"

attempts = 0
max_attempts = 3

while attempts < max_attempts:
    print(f"\nAttempt {attempts + 1}:")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("Login Successful")
        break
    else:
        print("Invalid credentials")
        attempts += 1

if attempts == max_attempts:
    print("Account Locked")