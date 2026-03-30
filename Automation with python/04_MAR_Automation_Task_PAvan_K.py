'''XPath Assignment — https://the-internet.herokuapp.com/login

# 1. Absolute XPath
#Starts from the root of the HTML document. Fragile — breaks if structure changes.
#Element: Absolute XPath:

Username:/html/body/div[2]/div/div/form/div[1]/div/input
Password:/html/body/div[2]/div/div/form/div[2]/div/input
Login Button:/html/body/div[2]/div/div/form/button

#2. Relative XPath
#Starts with // — searches anywhere in the DOM. More robust and preferred.
#Element: Relative XPath:

Username//input[@id='username']
Password//input[@id='password']
Login Button//button[@type='submit']

3. XPath Using Specific Attributes
#Using id:

xpath//input[@id='username']
//input[@id='password']
//button[@id='login-button']

#Using name:

xpath:
//input[@name='username']
//input[@name='password']

#The login button has no name attribute on this page.

#Using type:

xpath//input[@type='text']  → Username
//input[@type='password']   → Password
//button[@type='submit']    → Login Button
#=======================================================================================
Task 2: Attribute-Based XPath
Site: https://demoqa.com/text-box
Syntax: //tagname[@attribute='value']

#Email Field:

xpath:
//input[@id='userEmail']
//input[@placeholder='name@example.com']
//input[@type='email']
-------------------------------------------------
#Submit Button:

xpath:
//button[@id='submit']
//button[@type='submit']
//button[@class='btn btn-primary']
-----------------------------------------------
#Any Heading
xpath:
//h1[@class='main-header']
//h5[@id='userName-label']
//h1[contains(text(),'Text Box')]
--------------------------------------------------
#Any Link
xpath:
//a[@href='/']
//a[@class='home-button']
//nav//a[1]
=======================================================================================================================

Task 3: Text-Based XPath
Site: https://the-internet.herokuapp.com/login
Syntax: //tagname[text()='Exact Text']

#Button with text "Login" :

xpath:
// Exact match
//button[text()='Login']

// Partial match (safer)
//button[contains(text(),'Login')]

// Normalize whitespace (handles hidden spaces)
//button[normalize-space()='Login']

#Link with text "Forgot Password":

Found at: https://the-internet.herokuapp.com/forgot_password

xpath:
// Exact match
//a[text()='Forgot Password']

// Partial match
//a[contains(text(),'Forgot')]

// Using href attribute instead
//a[@href='/forgot_password]

'''