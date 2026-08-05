# Secret Code Guessing Game
# topics: while True loops, break/continue, random module, string validation

import random

name = input("Enter your name : ").strip().capitalize()
print("-" * 20)
print(f"Welcome, {name}")
print("-" * 20)

secret_code = random.randint(1, 10)

while True:
    user_input = input("Enter Secret Code (or 'quit') : ").strip().lower()

    if user_input == "":
        print("Enter something...!")
        continue

    if user_input == "quit":
        print(f"{name} quit!")
        break

    if not user_input.isdigit():
        print("Please enter a valid number!")
        continue

    user_int = int(user_input)

    if user_int < secret_code:
        print("Low")
    elif user_int == secret_code:
        print(f"Congratulations, {name}! You guessed it!")
        break
    else:
        print("High")
