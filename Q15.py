# Q15: Write a function to check whether a number is even or odd.
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

number = int(input("Enter an integer: "))
print("The number is", check_even_odd(number))
