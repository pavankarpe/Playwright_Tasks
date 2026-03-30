# ============================================================
# Task 10 – Mini Automation Framework
# File 2: login_test.py
# LoginTest inherits BaseTest and adds login-specific tests
# ============================================================

from Base_test import Base_test

class LoginTest(Base_test):
    """
    Test class for login functionality.
    Inherits setup() and teardown() from BaseTest.
    """

    def test_valid_login(self):
        """Test that a valid user can log in successfully."""
        print("✔ [Test]      Testing Valid Login...")

    def test_invalid_login(self):
        """Test that an invalid user sees an error."""
        print("✗ [Test]      Testing Invalid Login...")