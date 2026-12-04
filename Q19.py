# Q19: Write a function to check whether a string is a palindrome.


def is_palindrome(text):
    return text == text[::-1]

value = input("Enter a string: ")

if is_palindrome(value):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
