#4 Feb Task: Python String Fundamentals
#------------------------------------------
#---------------Learning Concept of string fundamental--------------------------------------
#What is String in python
#Strings in python are surrounded by either single quotation marks, or double quotation marks.
print(f"\nWhat is string:")
name = "Pavan"                         # double quote
role = 'Tester'                        # Single quote
print(name)
print(role)
#----------------------------------------------------------------------------------------------

#String Declaration
#Python allows single or double quotes.
print(f"\nString Declaration:")
S1 = "Hello"
S2 = 'World'
print(S1)
print(S2)
#-----------------------------------------------------------------------------------------------

#String Indexing(Access characters)
#Each character has an index (position).
print(f"\nString Indexing:")
face = "smile"
print(face[0]) #s
print(face[1]) #m
print(face[2]) #i
print(face[3]) #l
print(face[4]) #e
#Negative indexing---------------------------------------------------
print(face[-1]) #e
print(face[-2]) #l
print(face[-3]) #i
print(face[-4]) #m
print(face[-5]) #s
#-------------------------------------------------------------------------------------------------------

#String Slicing
#string[start:end]
print(f"\nString Indexing:")

text = "Automation"
print(text[0:4]) #Auto
print(text[4:10]) #mation
print(text[5:9]) #atio
print(text[:4]) #Auto
print(text[4:]) #mation
#---------------------------------------------------------------------------------------------------------

#len() function
#return total number of characters
print(f"\nLength function:")

text1 = "Testing"
text2 = "Playwright"
print(len(text1))
print(len(text2))
#---------------------------------------------------------------------------------------------------------

#String Concatination
print(f"\nConcatenation:")

first = "Manual"
second = "Testing"

result = first + " " + second
print(result)   # Manual Testing

#--------------------------------------------------------------------------------------------------------

#String repetation
print(f"\nrepetation:")
msg = "Error! "
print(msg * 3)
#-------------------------------------------------------------------------------------------------------

#lower() and upper()
print(f"\nlower() and upper():")
text = "Login Failed"

print(text.lower())  # login failed
print(text.upper())  # LOGIN FAILED
#--------------------------------------------------------------------------------------------------------

#strip() remover space from both side , lstrip() from left side only, rstrip() from right side only
print(f"\nstrip(), lstrip(), rstrip():")
text = "  hello  "

print(text.strip())   # "hello"
print(text.lstrip())  # "hello  "
print(text.rstrip())  # "  hello"
#---------------------------------------------------------------------------------------------------------

#replace()
print(f"\nreplace():")
msg = "Login Failed"
print(msg.replace("Failed", "Success"))
#---------------------------------------------------------------------------------------------------------

#split()
print(f"\nsplit():")
data = "username,password,email"
print(data.split(","))
#----------------------------------------------------------------------------------------------------------

#find()
print(f"\nfind():")
text = "Automation Testing"
print(text.find("Testing"))  # 11
#------------------------------------------------------------------------------------------------------------

#count()
print(f"\ncount():")
text = "test case test execution test"
print(text.count("test"))  # 3
#-------------------------------------------------------------------------------------------------------------

#String Comparison
print(f"\nComparision():")
actual = "Success"
expected = "Success"

print(actual == expected)  # True
print(actual != expected)  # False
#--------------------------------------------------------------------------------------------------------------

#Strings are Immutable
print(f"\nImmutable():")
text = text.replace("H", "h")
print(text)
#--------------------------------------------------------------------------------------------------------------
#-----------------------------------------------Task Starts--------------------------------------------------
#Task 1 : Basic String Creation
print(f"\nBasic String Creation ():")

username = "pavan"                  #Store username like test data
password = "pavan123"               #Store password not printed but used in login
expected_message = "Login successful"  # message expected after login

print("Test Case: Verify Login")
print("Username:", username)
"""print("Password:", password)"""
print("Expected Message:", expected_message)
#-----------------------------------------------------------------------------------------------------------------

#Task 2: String Length Validation
print(f"\nBasic Length Validation ():")
password = "pavan123"

print("Password Length:", len(password))   #len(password) count numbers of char in password

if len(password) >= 8:                 # check minimum 8 char password is.
    print("Password is valid")          # condition passed
else:                                   # condition is failed
    print("Password is too short")
#------------------------------------------------------------------------------------------------------------------

#Task 3: String Case Conversion
print(f"\nString Case Conversion  ():")
page_title = "My Shop"

print("Uppercase:", page_title.upper())        #convert into upper case
print("Lowercase:", page_title.lower())        #convert into lower case
#----------------------------------------------------------------------------------------------------------------

#Task 4: Trim Input Value
print(f"\nTrim Input Value  ():")
email = "   testuser@gmail.com   "   # Email with extra spaces

clean_email = email.strip()            # Remove spaces
print("Cleaned Email:", clean_email)
#----------------------------------------------------------------------------------------------------------------

#Task 5: String Comparison
print(f"\nString Comparison  ():")
actual_message = "Login Successful"
expected_message = "Login Successful"

if actual_message == expected_message:   # ==compare both string exactly
    print("TEST PASS")
else:
    print("TEST FAIL")
#-----------------------------------------------------------------------------------------------------------------

#Task 6: Split URL
print(f"\nSplit URL  ():")
url = "www.koderztechnology.com"

parts = url.split(".")                   # break URL wherever . appears

for part in parts:
    print(part)
#-------------------------------------------------------------------------------------------------------------------

#Task 7: Replace Text
print(f"\nReplace Text  ():")
error_message = "Error: Invalid password"

updated_message = error_message.replace("Invalid password", "Invalid credentials")
print(updated_message)
#-------------------------------------------------------------------------------------------------------------------

#Task 8: Count Occurrence
print(f"\nCount Occurrence  ():")
text = "test test automation test"

count = text.count("test")
print("Count of 'test':", count)
#-------------------------------------------------------------------------------------------------------------------








