# Q22: Write a function to find the largest element in a list.

def largest(numbers):
    if not numbers:
        return None

    maximum = numbers[0]
    for number in numbers:
        if number > maximum:
            maximum = number
    return maximum

values = [int(value) for value in input("Enter numbers separated by spaces: ").split()]
result = largest(values)

if result is None:
    print("The list is empty.")
else:
    print("Largest element:", result)
