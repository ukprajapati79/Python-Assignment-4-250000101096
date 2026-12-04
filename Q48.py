# Q48: Write a program to use the math module to calculate the value of a mathematical expression.

import math

x = float(input("Enter a value for x: "))

# Expression: sqrt(x^2 + 4)
if x * x + 4 >= 0:
    result = math.sqrt(x ** 2 + 4)
    print("Result:", result)
