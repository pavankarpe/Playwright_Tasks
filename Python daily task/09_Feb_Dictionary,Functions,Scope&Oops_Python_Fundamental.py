#Task 1: Create a Dictionary
#A Dictionary stores data in key: value format

employee = {
    "id": 101,
    "name": "Pavan",
    "role": "Test Engineer",
    "salary": 50000
}
#-----------------------------------------------------------------------------

# Print all keys and values--
print(f"\nPrint all keys & values: ")
print("keys:", employee.keys())
print("Values:", employee.values())
#-----------------------------------------------------------------------------

# Update Salary
print(f"\nPrint updated salary: ")
employee["salary"] = 60000                              # access the key and assign a new value
print("Updated Salary:", employee["salary"])            # Dictionary are mutable, so update is allowed
#--------------------------------------------------------------------------------------------------------------

#Add a New Key Location
print(f"\nNew Location added: ")
employee["location"] = "Hyderabad"                         #Add new location
print("New Location:", employee["location"])
#---------------------------------------------------------------------------------------------------------------

#Loop through dictionary and print readable output

print(f"\nloop through dictionary and print readable output: ")
print(f"\nEmployee details:")
for key,value in employee.items():      # items() --> gives key + value together
    print(f"{key} : {value}")
#---------------------------------------------------------------------------------------------------------------

#--------------------------------Task 2:Functions-------------------------------------------------------------

#Create the function
print(f"\nCreate the function for calculate bonus")
def calculate_bonus(salary):                     # Def--> Define function
    if salary > 50000:                            # salary --> input parameter
        bonus = salary * 0.10
    else:                                          #if / else --> applies bonus rule
        bonus = salary * 0.05
    return bonus                                   # return-> send bonus value back

salary = 60000
bonus_amount = calculate_bonus(salary)

print(f"Salary : {salary}")
print(f"Bonus  : {bonus_amount}")

#----------------------------------Task 3: Variable scope-----------------------------------------------------------

# Variable scope

#Create a globle variable
print(f"\nCreate global variable")
company_name = "Koderz technology"         #Create global variable
print("company_name : ", company_name)
#------------------------------------------------------------------------------------------------------------------

#Create a function using global & local variable
print(f"\nGlobal & local variable together: ")
company_name = "TechSoft Solutions"          # global variable which call by outside of function

def company_details():                          # function
    employee_count = 150                        #local variable
    print("Company Name:", company_name)
    print("Employee Count:", employee_count)

company_details()                                    # function call (important!)
#------------------------------------------------------------------------------------------------------------------
#--------------------------------------------Task 4: OOPS Concepts-------------------------------------------------


#Create Employee Class ----------------------------------------------------------------------
print(f"\nCreate Employee Class : ")
class Employee:                # Employee objects

    def __init__(self, name, role, salary):        #__init__: Constructor runs automatically when object is created
        self.name = name
        self.role = role
        self.salary = salary
#Methods(Functions inside class)
    def display_details(self):                       #self--> Represent current object
        print("Name   :", self.name)
        print("Role   :", self.role)
        print("Salary :", self.salary)

    def update_salary(self, new_salary):
        self.salary = new_salary
        print("Updated Salary :", self.salary)

#Create Employee Objects
emp1 = Employee("Pavan", "Test Engineer", 50000)         #emp1,emp2: real employee created from the class
emp2 = Employee("Arjun", "Automation Engineer", 60000)

#Call methods & display output
print("Employee 1 Details")
emp1.display_details()
emp1.update_salary(55000)

print("\nEmployee 2 Details")
emp2.display_details()
emp2.update_salary(70000)
#-----------------------------------------------------------------------------------------------------------------------------