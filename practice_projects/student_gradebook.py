# Student Gradebook Manager (using dictionary + loops)
# topics: dictionary, tuple, nested loops, try/except
# This is the refactored version of the earlier copy-paste heavy manual approach.

grade_book = {}

for i in range(1, 4):
    name = input(f"Enter name of student {i} :")

    marks_list = []
    for j in range(1, 6):
        while True:
            try:
                mark = int(input(f"Subject {j} marks :"))
                break
            except ValueError:
                print("Please enter a valid whole number.")
        marks_list.append(mark)

    grade_book[name] = tuple(marks_list)

for name, marks in grade_book.items():
    highest = max(marks)
    lowest = min(marks)
    total = sum(marks)
    percentage = total * 100 / 500

    print(f"Name       : {name}")
    print(f"Marks      : {marks}")
    print(f"Total      : {total}")
    print(f"Highest    : {highest}")
    print(f"Lowest     : {lowest}")
    print(f"Percentage : {percentage}%")
    print("-----------------------------------")
