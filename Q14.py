# Q14: Write a function to find the square and cube of a given number.

def square(number):
    return number ** 2

def cube(number):
    return number ** 3

value = float(input("Enter a number: "))
print("Square:", square(value))
print("Cube:", cube(value))
