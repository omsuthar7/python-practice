# Data Formatter - takes user data and prints it in a formatted card
# topics: variables, input(), operators, print formatting, type casting, try/except

try:
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    branch = input("Enter Branch: ")
    college_name = input("Enter College Name: ")
    height = float(input("Enter Height in cm: "))
    weight = float(input("Enter Weight in kg: "))
except ValueError:
    print("Invalid input! Age, height and weight must be numbers.")
else:
    print("\n----------Data Card----------")
    print("Name       :", name)
    print("Age        :", age)
    print("Birth Year :", 2025 - age)
    print("Branch     :", branch)
    print("College    :", college_name)
    print("Height     :", height)
    print("Weight     :", weight)
    print("Next Age   :", age + 1)
    print("BMI        :", round(weight / ((height / 100) ** 2), 2))
    print("------------------------------")
