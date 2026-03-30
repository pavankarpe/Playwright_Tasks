# ============================================================
# Task 10 – Mini Automation Framework
# File 1: base_test.py
# Contains the BaseTest class with setup and teardown methods
# ============================================================

class BaseTest:
    """
    Base class for all test classes.
    Provides common setup and teardown lifecycle methods
    that run before and after every test.
    """

    def setup(self):
        """Called before each test – prepares the test environment."""
        print("🚀 [Setup]    Launching Browser...")

    def teardown(self):
        """Called after each test – cleans up the test environment."""
        print("🛑 [Teardown] Closing Browser...")