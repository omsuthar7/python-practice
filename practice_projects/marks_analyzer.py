# Marks Analyzer
# topics: list, tuple, loops, try/except

marks = []

for i in range(1, 6):
    while True:
        try:
            m = int(input(f"Enter marks for subject {i} :"))
            break
        except ValueError:
            print("Please enter a valid whole number.")
    marks.append(m)

mark_tuple = tuple(marks)   # convert list to tuple once all marks are collected

total = sum(mark_tuple)
percentage = total * 100 / 500

highest = max(mark_tuple)
lowest = min(mark_tuple)

ascending = sorted(mark_tuple)

print("---------MARKS----------")
print("Marks (list)         :", marks)
print("Marks (tuple)        :", mark_tuple)
print("Total                :", total)
print("Percentage           :", percentage, "%")
print("Highest              :", highest)
print("Lowest               :", lowest)
print("Sorted               :", ascending)
print("Reversed using slice :", mark_tuple[::-1])
print("--------------------")
