# Task 1: Single Inheritance with Method Overriding
# ============================================
class Vehicle:                    #vehical is parent class
    def start_engine(self):           # method
        print("Vehicle engine started")    #method call print vehicle engine started

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started with keyless ignition")

# Parent reference pointing to parent object
vehicle = Vehicle()
vehicle.start_engine()
# Output: Vehicle engine started

# Parent reference pointing to child object
vehicle_ref = Car()
vehicle_ref.start_engine()
# Output: Car engine started with keyless ignition
# Reason: Method overriding → runtime polymorphism

# Child reference
car = Car()
car.start_engine()
#==================================================================================================================
'''OUTPUT EXPLANATION:
-------------------
1. When we call start_engine() using parent reference to parent object:
   - It executes Vehicle's start_engine() method
   - Output shows generic vehicle starting procedure

2. When we call start_engine() using child reference to child object:
   - It executes Car's overridden start_engine() method
   - Output shows car-specific starting procedure
   - This is method overriding in action

3. When we call start_engine() using parent reference to child object:
   - Even though reference type is Vehicle, the actual object is Car
   - At runtime, Python determines the object's actual type and calls Car's method
   - This demonstrates runtime polymorphism (dynamic method dispatch)'''
#===================================================================================================================
#Task 2 : Multilevel Inheritance  -- Multilevel inheritance - user - admin -superadmin
print(f"==============================")
class User:
    def login(self):
        print("User can login")

    def view_profile(self):
        print("User can view profile")

class Admin(User):
    def manage_users(self):
        print("Admin can manage users")

class SuperAdmin(Admin):
    def system_settings(self):
        print("SuperAdmin can manage system settings")

# User level
print(f"\n=========User level ===============")
user = User()
user.login()
user.view_profile()

# Admin level
print(f"\n=========Admin level==============")
admin = Admin()
admin.login()          # inherited
admin.view_profile()   # inherited
admin.manage_users()   # own method

# SuperAdmin level
print(f"\n=========Super Admin level================")
super_admin = SuperAdmin()
super_admin.login()            # inherited from User
super_admin.manage_users()     # inherited from Admin
super_admin.system_settings()  # own method
#====================================================================================================================
'''ACCESSIBILITY EXPLANATION:
--------------------------
User Level:
- Can access: login(), view_profile()
- Cannot access: Admin/SuperAdmin specific methods

Admin Level:
- Can access: All User methods + manage_users(), view_dashboard()
- Cannot access: SuperAdmin specific methods

SuperAdmin Level:
- Can access: All User and Admin methods + system_configuration(), audit_logs()'''
#====================================================================================================================

#====================================================================================================================
#Task 3: Method Overriding (Polymorphism) -----Hierarchical inheritance
print(f"==============================")
class Browser:                               #Browser is parent class
    def open(self):                           #open() is method
        print("Opening browser")

class Chrome(Browser):                              #chrome is child class
    def open(self):                                  ##open() is method is override here
        print("Opening Chrome browser")

class Firefox(Browser):                             #firefox is clid class
    def open(self):                                   #open() is method is override here
        print("Opening Firefox browser")

class Edge(Browser):                                 # #chrome is child class
    def open(self):                                   # #open() is method is override here
        print("Opening Edge browser")
                                                      #open() method is override 3 times
# Same reference type (Browser)
browser: Browser

browser = Chrome()
browser.open()                                       # it will open Chrome browser

browser = Firefox()
browser.open()                                       # it will open firefox browser

browser = Edge()
browser.open()                                       # it will open Edge browser
#=====================================================================================================================
'''This is demonstrated by:
1. All objects are stored in a list with Browser reference type
2. When we call browser.open(), Python looks at the actual object type
3. Calls the appropriate overridden method for each specific browser'''
#=====================================================================================================================

#=====================================================================================================================
#Task 4: Polymorphism Using Functions
print(f"==============================")
def launch_browser(browser):
    browser.open()

launch_browser(Chrome())
launch_browser(Firefox())
launch_browser(Edge())
#=====================================================================================================================
'''POLYMORPHISM: All browser objects (Chrome, Firefox, Edge) inherit 
   from Browser class and implement the open() method. Even though they 
   have different implementations, they share the same method signature
   
   Method Overriding: Each browser class provides its own implementation 
  of the open() method.
- Subtype Polymorphism: Different types (Chrome, Firefox, Edge) can be 
  used interchangeably where a Browser type is expected.
- Interface Polymorphism: The launch_browser() function works with any 
  object that implements the open() method.'''
#=====================================================================================================================

#=====================================================================================================================
#Task 5: Real Automation Use Case
print(f"==============================")
class BaseTest:
    def setup(self):                        #browser launch logic
        print("Base setup: Launch browser")

    def teardown(self):                       #Browser close logic
        print("Base teardown: Close browser")

class LoginTest(BaseTest):
    def setup(self):                    #Setup() method override
        print("LoginTest setup: Launch browser and navigate to login page")

class PaymentTest(BaseTest):
    def setup(self):
        print("PaymentTest setup: Launch browser and navigate to payment page")

# Execute tests
test1 = LoginTest()
test1.setup()
test1.teardown()

test2 = PaymentTest()
test2.setup()
test2.teardown()
#=====================================================================================================================
'''BASE TEST CLASS (BaseTest):
   - Provides common infrastructure (setup/teardown)
   - Defines test execution template (execute_test method)
SPECIFIC TEST CLASSES (LoginTest, PaymentTest):
   - Inherit common functionality from BaseTest
   - Override setup() for test-specific preparations'''
#=====================================================================================================================

#=====================================================================================================================
#Task 6: super() Keyword Practice
print(f"\n==============================")
class Employee:
    def __init__(self, company):
        self.company = company

class Tester(Employee):
    def __init__(self, company, role):
        super().__init__(company)   # Call parent constructor(employee)
        self.role = role

    def display_details(self):
        print("Company:", self.company)
        print("Role:", self.role)

tester = Tester("OpenAI", "Automation Tester")
tester.display_details()
#====================================================================================================================
'''super() KEYWORD EXPLANATION:
---------------------------
The super() keyword is used to call methods from the parent class.
It's particularly useful in inheritance scenarios:

IN CONSTRUCTORS (__init__):
   - super().__init__() calls the parent class constructor
   - Ensures parent attributes are properly initialized
   - Must be called before accessing parent attributes in child

IN METHOD OVERRIDING:
   - super().method_name() calls parent's version of the method
   - Allows extending functionality rather than replacing it
   - Enables code reuse while adding new features

3. MULTIPLE INHERITANCE:
   - super() follows Method Resolution Order (MRO)
   - Ensures all parent classes are called in correct order'''
#====================================================================================================================