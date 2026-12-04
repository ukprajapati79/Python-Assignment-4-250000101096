# Q41: Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.

import square_module

number = float(input("Enter a number: "))
print("Square:", square_module.square(number))
