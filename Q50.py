# Q50: Write a program to create a simple user-defined package containing two modules and import functions from both modules.
from student_package.addition import add
from student_package.multiplication import multiply

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))

print("Addition:", add(first, second))
print("Multiplication:", multiply(first, second))
