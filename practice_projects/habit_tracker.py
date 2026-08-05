# Habit Tracker
# topics: functions, dict, set, list, menu-driven while loop, shared state

habits = set()
habit_counts = {}
todays_completed = []


def get_user_details():
    name = input("Enter your name :")
    print(f"\nWelcome {name},")


def add_habit():
    habit = input("\nEnter habit :")
    if habit in habits:
        print("\n\tHabit already exists!")
    else:
        habits.add(habit)
        habit_counts[habit] = 0


def mark_habit_completed():
    selected_habit = input("Select habit :")
    if selected_habit in habits:
        habit_counts[selected_habit] += 1
        todays_completed.append(selected_habit)
    else:
        print("\n\tPlease add this habit first")


def view_all_habits():
    if not habit_counts:
        print("\n\tNo habits added yet.")
        return
    for key, val in habit_counts.items():
        print(f"{key} completed: {val}")


def daily_productivity_report():
    today_score = sum(habit_counts.values())
    if today_score >= 5:
        print("\n\t\tLEVEL : HIGH")
    elif today_score >= 3:
        print("\n\t\tLEVEL : MID")
    else:
        print("\n\t\tLEVEL : LOW")


def reset_daily_data():
    todays_completed.clear()
    for habit in habit_counts:
        habit_counts[habit] = 0


def main():
    get_user_details()

    while True:
        print("\n\n==========MENU==========")
        print("1. Add a new habit")
        print("2. Mark habit as completed")
        print("3. View all habits")
        print("4. View today's productivity report")
        print("5. Reset daily data")
        print("6. Exit program")
        print("========================")

        raw_choice = input("\nEnter Choice :")
        # FIX: previously `choice` started as int 0, then `.isdigit()` was called on
        # it directly, which crashed immediately since ints have no .isdigit() method.
        if not raw_choice.isdigit():
            print("\nEnter valid choice")
            continue

        choice = int(raw_choice)

        if choice == 1:
            add_habit()
        elif choice == 2:
            mark_habit_completed()
        elif choice == 3:
            view_all_habits()
        elif choice == 4:
            daily_productivity_report()
        elif choice == 5:
            reset_daily_data()
        elif choice == 6:
            print("\n\tGOOD BYE!....exiting program...")
            break
        else:
            print("\nEnter valid choice")


if __name__ == "__main__":
    main()
