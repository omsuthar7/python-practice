# Student Management and Utility Project
# topics: variables, data types, input(), type casting, operators, strings,
#         list, tuple, dictionary, set, conditions, loops, functions

SUBJECTS = ["Maths", "Physics", "Data Science", "Web Dev", "OOPI"]


def get_int_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")


def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "D"


# ---------- Phase 1: Basic Info ----------

name = input("Enter your name :")
age = get_int_input("Enter your age :")
branch = input("Enter your branch :")

print("\n----------Student Information----------")
print("Name      :", name)
print("Age       :", age)
print("Branch    :", branch)
print("---------------------------------------")

# ---------- Phase 2: Marks Analysis ----------

marks_dict = {}
for subject in SUBJECTS:
    marks_dict[subject] = get_int_input(f"Enter marks for {subject} :")

marks_list = list(marks_dict.values())
marks_tuple = tuple(marks_list)

total_score = sum(marks_tuple)
percentage = (total_score * 100) / (len(SUBJECTS) * 100)
lowest_marks = min(marks_tuple)
highest_marks = max(marks_tuple)

print("\n----------Marks Analysis----------")
print("Marks         :", marks_list)
print("Total score   :", total_score)
print("Percentage    :", percentage)
print("Lowest marks  :", lowest_marks)
print("Highest marks :", highest_marks)
print("----------------------------------")

# ---------- Phase 3: Grades ----------
# FIX: previously 5 near-identical if/elif blocks (one per subject) were hardcoded.
# Replaced with a single loop + get_grade() function -- same result, far less repetition.

grades_dict = {}
failed = any(m < 33 for m in marks_tuple)

if failed:
    print("\nSorry, you are Failed!")
else:
    for subject, marks in marks_dict.items():
        grades_dict[subject] = get_grade(marks)

    print("\n----------GRADE----------")
    for subject, grade in grades_dict.items():
        print(f"{subject} grade :", grade)
    print("-------------------------")

# ---------- Phase 4: Dictionary recap (subject wise) ----------

print("\n----------Subject wise marks-----------")
for subject, marks in marks_dict.items():
    print(f"{subject:<15}: {marks}")
print("Total subjects :", len(marks_dict))
print("---------------------------------------")

# ---------- Phase 5: Set (unique subjects re-entered) ----------
# FIX: previously the local variable was named `set`, shadowing the builtin set() type.

print("\n---Re-entering subject names (to demonstrate sets)...")
unique_subjects = set()
for i in range(1, 6):
    unique_subjects.add(input(f"Re-enter subject {i} name :"))

print("\n----------SET----------")
print("Unique subjects entered :", unique_subjects)
print("Count of unique subjects:", len(unique_subjects))
print("-----------------------")

# ---------- Phase 6: Menu ----------

while True:
    print("\n========== MENU ==========")
    print("1. View Student Info")
    print("2. View Marks & Result")
    print("3. View Grades")
    print("4. View Subject wise marks")
    print("5. Exit!")
    print("============================")

    choice = get_int_input("Enter your choice :")

    if choice == 1:
        print("\n----------Student Information----------")
        print("Name      :", name)
        print("Age       :", age)
        print("Branch    :", branch)
        print("---------------------------------------")
    elif choice == 2:
        print("\n----------Marks Analysis----------")
        print("Marks         :", marks_list)
        print("Total score   :", total_score)
        print("Percentage    :", percentage)
        print("Lowest marks  :", lowest_marks)
        print("Highest marks :", highest_marks)
        print("----------------------------------")
    elif choice == 3:
        print("\n----------GRADE----------")
        if failed:
            print("No grades available (failed minimum marks requirement).")
        else:
            for subject, grade in grades_dict.items():
                print(f"{subject} grade :", grade)
        print("-------------------------")
    elif choice == 4:
        print("\n----------Subject wise marks-----------")
        for subject, marks in marks_dict.items():
            print(f"{subject:<15}: {marks}")
        print("Total subjects :", len(marks_dict))
        print("---------------------------------------")
    elif choice == 5:
        print("\nThanks for visiting, Good Bye!")
        print("Exiting program...")
        break
    else:
        print("\nInvalid choice! Enter a choice between 1 to 5")
