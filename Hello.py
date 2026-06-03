# This is the Python file from the GitTest file in the repository. It contains a simple function
#  that prints "Hello, World!" to the console.

name = input("Please enter your name: ")
if len(name) == 0:
    print("Name can not be empty")
else:
    print(f"Hello, {name}!")