### ASSIGNMENT - 5 ###

## topics : file handling, JSON, list comprehension, exception handling

import json


'''Q1. Opens "names.txt" in write mode, writes 5 names entered by the user,
then opens the same file in read mode and prints all names.'''

with open("names.txt", "w") as f:
    for i in range(1, 6):
        name = input(f"Enter name {i} :")
        f.write(name + "\n")

with open("names.txt", "r") as f:
    print("\nNames in file :")
    print(f.read())


'''Q2. Opens "log.txt" in append mode, adds a new log entry,
then opens the file in read mode and prints all logs.'''

with open("log.txt", "a") as f:
    f.write("Program run successfully\n")

with open("log.txt", "r") as f:
    print("Logs :")
    print(f.read())


'''Q3. Has a list of numbers, uses list comprehension to keep only numbers > 15, and prints it.'''

numbers = [5, 10, 15, 20, 25]
filtered = [n for n in numbers if n > 15]
print("Original :", numbers)
print("Filtered (>15) :", filtered)


'''Q4. Create a dictionary of 3 cities and their populations. Save it to "cities.json".
Load the JSON and print each city. Ask for a new city & population, update the file.'''

cities = {"Delhi": 32900000, "Mumbai": 20700000, "Bangalore": 13200000}

with open("cities.json", "w") as f:
    json.dump(cities, f)

with open("cities.json", "r") as f:
    loaded_cities = json.load(f)
    print("\nCities :")
    for city, population in loaded_cities.items():
        print(f"{city} : {population}")

new_city = input("Enter a new city name :")
new_population = int(input("Enter its population :"))
loaded_cities[new_city] = new_population

with open("cities.json", "w") as f:
    json.dump(loaded_cities, f)

print("cities.json updated!")


'''Q5. Tries to open "data.txt" in read mode. If the file doesn't exist,
catch the exception and print "File not found!".'''

try:
    with open("data.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found!")
