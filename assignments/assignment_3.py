### ASSIGNMENT - 3 ###

## topics : strings, list, tuple, dictionary, set

'''Q1. Ask the user for a string and check whether it is a palindrome or not.'''

s = input("Enter a string :")
reversed_s = s[::-1]
if s == reversed_s:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")


'''Q2. Given a list of integers compute the average of all numbers in the list.'''

nums = [4, 8, 15, 16, 23, 42]
average = sum(nums) / len(nums)
print("List :", nums)
print("Average :", average)


'''Q3. Input two lists of integers from the user. Merge them into one list and sort the result.'''

list1 = [int(x) for x in input("Enter list1 numbers separated by space :").split()]
list2 = [int(x) for x in input("Enter list2 numbers separated by space :").split()]
result = sorted(list1 + list2)
print("list1 =", list1)
print("list2 =", list2)
print("result =", result)


'''Q4. Given a tuple of integers, create a tuple of all even numbers and a tuple of all odd numbers.'''

numbers = (10, 15, 22, 33, 40, 51, 66)
evens = tuple(n for n in numbers if n % 2 == 0)
odds = tuple(n for n in numbers if n % 2 != 0)
print("Numbers :", numbers)
print("Evens   :", evens)
print("Odds    :", odds)


'''Q5. Create a dictionary where keys = student names, values = marks (integer).
Write a menu-based program: A-Add, B-Update marks, C-Search, D-Display all.'''

students = {}

while True:
    key = input("\nA-Add | B-Update | C-Search | D-Display | Q-Quit :").strip().upper()

    if key == "A":
        name = input("Student name :")
        marks = int(input("Marks :"))
        students[name] = marks
    elif key == "B":
        name = input("Student name to update :")
        if name in students:
            students[name] = int(input("New marks :"))
        else:
            print("Student not found!")
    elif key == "C":
        name = input("Student name to search :")
        print(f"{name} : {students[name]}" if name in students else "Student not found!")
    elif key == "D":
        for name, marks in students.items():
            print(f"{name} : {marks}")
    elif key == "Q":
        break
    else:
        print("Invalid option!")


'''Q6. Given a list of words, create a dictionary that maps each word to its length.'''

words = ["apple", "banana", "kiwi", "cherry", "mango"]
word_lengths = {word: len(word) for word in words}
print(word_lengths)


'''Q7. Write a program that takes a string from the user and prints the number of spaces in it.'''

text = input("Enter a string :")
print("Number of spaces :", text.count(" "))


'''Q8. Write a program to check whether two lists share no common elements. [Hint - use sets]'''

listA = [1, 2, 3, 4]
listB = [5, 6, 7, 8]
if set(listA).isdisjoint(set(listB)):
    print("No common elements")
else:
    print("Common elements :", set(listA) & set(listB))


'''Q9. Given a list, print all elements that appear more than once in the list. [Hint - use sets]'''

items = [1, 2, 3, 2, 4, 5, 1, 6]
seen = set()
duplicates = set()
for item in items:
    if item in seen:
        duplicates.add(item)
    else:
        seen.add(item)
print("Duplicates :", duplicates)


'''Q10. Ask the user for a string and print all unique characters and the count of unique characters.'''

text2 = input("Enter a string :")
unique_chars = set(text2)
print("Unique characters :", unique_chars)
print("Count of unique characters :", len(unique_chars))
