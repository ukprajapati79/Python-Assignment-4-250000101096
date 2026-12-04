# Q16: Write a function to find the greatest among three numbers.

def greatest(a, b, c):
    return max(a, b, c)

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))
third = float(input("Enter third number: "))

print("Greatest number:", greatest(first, second, third))
