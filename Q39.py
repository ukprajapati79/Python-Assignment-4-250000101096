# Q39: Write a program to modify a global variable inside a function using the global keyword.

count = 10

def update_count():
    global count
    count = count + 5

print("Before function call:", count)
update_count()
print("After function call:", count)
