# Integer datatype - whole numbers
print(f"\nInteger datatype examples: ")
x = 10
y = 20
# Print
print(x)
print(y)
#--------------------------------------------------

# Float Datatype - Decimal numbers
print(f"\ndecimal datatype examples: ")
temperature = 92.5
pi = 3.14159
# Print
print("Temperature", temperature)
print("Pi", pi)
#----------------------------------------------------

# String - Text Data
print(f"\nstring datatype examples: ")
name = "Pavan"
role = "software tester"
# Print
print("Name =", name)
print("Role =", role)
#-------------------------------------------------------

#Boolean datatypes - true or false values
print(f"\nboolean datatype examples: ")
Task1 = True
Task2 = False
#Print
print("Task1 :" , Task1)
print("Task2 :" , Task2)
#---------------------------------------------------------

#List datatype - order collection/ order changeable
print(f"\nlist datatype examples: ")
Cricket = ("bat", "ball", "Helmet")
number = (1,2,3,4,5)
mixed = (1,"phone", 10.5,True)
#Print
print("Cricket :" , Cricket)
print("Number :" , number)
print("Mixed :" , mixed)
#--------------------------------------------------------

#Tuple datatype -  order collection/ order unchangeable
print(f"\ntuple datatype examples: ")
tuple1 = ("orange", "grapes", "Banana", "orange", "banana")
tuple2 = (1,5,8,9,7)
print("tuple1 :" , tuple1)
print("tuple2 :" , tuple2)
#---------------------------------------------------------

#Set datatype - Unordered/ unchangable/do not allow duplicate values
print(f"\nSet datatype examples: ")
fruits1 = {"orange", "grapes", "Banana", "orange", "banana"}
fruits2 = {"orange", "grapes", "Banana", True, 1, 0}
# Print
print("fruits1 :" , fruits1)
print("fruits2 :" , fruits2)
#-------------------------------------------------------------

#Dictionary datatypes - order changable/ do not allow duplicates value
print(f"\nDictionary datatype examples: ")
Car = {"brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]}
#Print
print("Car :" , Car)
#----------------------------------------------------------------

#Arithmaic Operators
#Additonal operator - (x + y)
print(f"\nAdditonal operator examples: ")
x = 12
y = 14
z = 30
s = 10
# Print
print("x + y =", x + y)
print("z + s =", z + s)
#----------------------------------------------------------------

#Subtraction Operator - ( x - y)
print(f"\nSubtraction operator examples: ")
E = 100
R = 50
U = 40
I = 15
# Print
print("E - R =", E - R)
print("U - I =", U - I)
#---------------------------------------------------------------

#Multiplication Operator - ( x * y)
print(f"\nMultiple operator examples: ")
AB = 7
CD = 8
#Print
print("AB * CD = ", AB * CD)
#------------------------------------------------------------------

#Division Operator - ( x / y)
print(f"\nDivision operator examples: ")
A = 72
B = 8
#Print
print("A /B =", A/B)
#-------------------------------------------------------------------
#Modulus Operator - ( x % y)
print(f"\nModulus operator examples: ")
A = 102
B = 5
#Print
print("A % B =", A%B)
#----------------------------------------------------------------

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
#----------------------------------------------------------------------

#Concatenation
#String Concatenation using +
print(f"\nString Concatenation examples: ")
first_name = "Pavan"
last_name = "K"
full_name = first_name + " " + last_name
#Print
print("first_name =", first_name)
print("last_name =", last_name)
#----------------------------------------------------------------------

#Combination string with variables
print(f"\nCombination String Concatenation examples: ")
city = "Mumbai"
country = "India"
greeting = "Welcome to " + city + ", " + country + "!"
#Print
print("greeting =", greeting)






