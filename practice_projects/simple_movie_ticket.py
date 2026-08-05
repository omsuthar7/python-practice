# Simple Movie Ticket System
# topics: conditionals, comparison & logical operators, try/except

try:
    age = int(input("Enter your Age :"))
except ValueError:
    print("Invalid input! Age must be a whole number.")
else:
    is_wed = input("Is it Wednesday? yes/no :").strip().lower()

    if age <= 0:
        print("Age is invalid!")
    else:
        if age < 5:
            ticket_price = 0
        elif 5 < age < 12:
            ticket_price = 100
        elif 12 <= age < 19:
            ticket_price = 150
        else:
            ticket_price = 200

        if is_wed == "yes":
            ticket_price = ticket_price - (ticket_price * 25 / 100)

        print("Ticket price :", ticket_price)
