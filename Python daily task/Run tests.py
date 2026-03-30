# ============================================================
# Task 10 – Mini Automation Framework
# File 3: run_tests.py
# Entry point – creates instances and runs all test methods
# ============================================================

from Login_test import Login_test

def run_test(test_instance, test_method):
    """
    Helper function that runs a single test with setup/teardown.
    Wraps any test method in the full lifecycle:
        setup → test → teardown
    """
    print("-" * 40)
    test_instance.setup()
    test_method()
    test_instance.teardown()
    print("-" * 40)


# ──────────────────────────────
# Main Test Runner
# ──────────────────────────────
print("=" * 40)
print("      MINI AUTOMATION FRAMEWORK")
print("=" * 40)

# Create an instance of LoginTest
def login_test():
    pass


test = login_test()

# Run all test methods
print("\nRunning: test_valid_login")
run_test(test, test.test_valid_login)

print("\nRunning: test_invalid_login")
run_test(test, test.test_invalid_login)

print("\n✅ All tests completed.")
print("=" * 40)