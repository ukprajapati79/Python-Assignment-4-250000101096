# Q35: Write a function that returns both the sum and product of two numbers.

def sum_and_product(a, b):
    return a + b, a * b

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))

total, product = sum_and_product(first, second)
print("Sum:", total)
print("Product:", product)
