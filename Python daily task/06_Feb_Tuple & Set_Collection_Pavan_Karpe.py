# Task A - Tuple
from numbers import Number

#Create a tuple  with 5 employee names
print(f"\nCreate 5 employees names: ")
employees = ("Pavan", "Nikhil", "Rohit", "Shubham", "Naved")
print(employees)
#--------------------------------------------------------------------------------

#Print length of the tuple
print(f"\nLength of employees list: ")
employees = ("Pavan", "Nikhil", "Rohit", "Shubham", "Naved")
print("Length of tuple:", len(employees))                # len() tells how many element are in the tuple
#-----------------------------------------------------------------------------------------------------------

# Print First & Last Element
print(f"\nFirst & Last names of employees tuple: ")
employees = ("Pavan", "Nikhil", "Rohit", "Shubham", "Naved")
print("First Employee Name: ", employees[0])
print("Last Employees Name: ", employees[-1])
#---------------------------------------------------------------------------------------------------------------

#Modify any value in the tuple
#employees = ("Pavan", "Nikhil", "Rohit", "Shubham", "Naved")
#employees[1] = "Shrihari"                              # tuple are immutable - once created data cannot be change
#-----------------------------------------------------------------------------------------------------------------

#Create a tuple with duplicate values and print it
print(f"\n Print duplicate values: ")
Team = ("QA", "Dev", " Manager", " QA")                 # Tuple allow duplicate values
print("Team: ", Team)
#----------------------------------------------------------------------------------------------------------------

#Convert the tuple into a list, update one value, then convert it back to a tuple
print(f"\n convert tuple -> list-->update value -->tuple: ")
emp_list = list(employees)             #List of employees
emp_list[2] = "Karan"                  #update employees
employees = tuple(emp_list)             #again tuple
print(employees)
#----------------------------------------------------------------------------------------------------------------

#Use tuple unpacking to assign values to variables
print(f"\n Tuple unpacking to assign values to variable : ")
emp1, emp2, emp3, emp4, emp5 = employees

print("emp1 :", employees[0])
print("emp2 :", employees[1])
print("emp3 :", employees[2])
#-----------------------------------------------------------------------------------------------------------------

#--------------------------------Task B : Set Task-----------------------------------------------------------------
print(f"\n Task B : Set: ")
#Create a set with duplicate elements
print(f"\n Set with duplicate elements : ")
numbers = {1,2,3,3,4,4,5}                  # used curly brackets to get proper result for duplicate values
print(numbers)
#------------------------------------------------------------------------------------------------------------------

#Add and remove elements using set methods
print(f"\n Add and remove elements using set method")
numbers.add(6)                                #Add() -->add elements
print(numbers)

numbers.remove(2)                             #remove()  -->remove element
print(numbers)
#------------------------------------------------------------------------------------------------------------------

# Set Operations
print(f"\n Set operations with Union, Intersection and Difference ")
Number_Set1 = {1,2,3,4,}
Number_Set2 = {3,4,5,6}

print("Union:", Number_Set1 | Number_Set2)                       #Union--> All Element
print("Intersection:", Number_Set1 & Number_Set2)                #Intersection--> Common Element
print("Difference:", Number_Set1 - Number_Set2)                  #Difference --> Element in set1 but not set2
#------------------------------------------------------------------------------------------------------------------

#Check whether an element exists in a set
print(f"\nElement exist in set")
Number_Set1 = {1,2,3,4,}
Number_Set2 = {3,4,5,6}

print(3 in Number_Set1)
print(10 in Number_Set2)
#-------------------------------------------------------------------------------------------------------------------

#Convert a list with duplicates into a set
print(f"\nConvert list with duplicate into a set: ")
Cars = ["Punch", "Sierra", "Swift", "Punch"]
unique_Cars = set(Cars)                 # remove the duplicate from a list
print(unique_Cars)
#-------------------------------------------------------------------------------------------------------------------

"""#Explain why indexing is not allowed in sets
print(f"\nExplain why indexing is not allowed in sets")
Number_Set1 = {1,2,3,4,}
print(Number_Set1[0])       # Set are unordered , no fixed position, Element stored randomly"""
#-------------------------------------------------------------------------------------------------------------------