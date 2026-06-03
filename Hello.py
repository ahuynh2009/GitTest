# This is the Python file from the GitTest file in the repository. It contains a simple function
#  that prints "Hello, World!" to the console.

name = input("Please enter your name: ")
if len(name) == 0:
    print("Name can not be empty")
else:
    print(f"Hello, {name}!")

# This part of the code prompts the user to enter their age and checks if the input is empty. If it is not empty, it prints the age back to the user.
age = input("Please enter your age: ")
if len(age) == 0:
    print("Age can not be empty")
else:
    print(f"You are {age} years old.")

# This part of the code prompts the user to enter their favorite color and checks if the input is empty. If it is not empty, it prints the favorite color back to the user.
color = input("Please enter your favorite color: ")
if len(color) == 0:
    print("Favorite color can not be empty")    
else:
    print(f"Your favorite color is {color}.")