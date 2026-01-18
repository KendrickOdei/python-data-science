#def greetings(name):
    #print("Hi" + " "+ name)

age = int(input("Enter your age: "))

if age != int:
    print("Age must be an integer")

if age < 0:
    raise ValueError("Error age must be positive ")

print("valid number")