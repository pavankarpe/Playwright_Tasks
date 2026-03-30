# Task 1 : write a program

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed")

except ValueError:
    print("Error: Please enter valid integer numbers")

else:
    print("Division successful")

finally:
    print("Program execution completed")

#=====================================================================================================================
#Task 2: Create a program that:
try:
    my_list = list(map(int, input("Enter list elements separated by space: ").split()))
    index = int(input("Enter index: "))

    print("Element at index:", my_list[index])

except IndexError:
    print("Error: Index out of range")

except ValueError:
    print("Error: Please enter valid integers")

except TypeError:
    print("Error: Invalid type")

finally:
    print("Program finished")
