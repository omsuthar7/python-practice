### ASSIGNMENT - 2 ###

## topics : if - elif - else, functions, loops

'''Q1. Write a program that takes salary as input. Using conditional statements,
calculate the final tax rate based on these rules:
• If salary < 30,000 → 5%
• If salary is 30,000–70,000 → 15%
• If salary > 70,000 → 25%'''

salary = int(input("Enter salary :"))
tax_rate = 0
tax = 'NA'

if salary < 30000:
    tax = "5%"
    tax_rate = salary * (5 / 100)
elif 30000 <= salary <= 70000:          # FIX: range(30000,70000) excluded 70000 itself, causing salary == 70000 to fall through
    tax = "15%"
    tax_rate = salary * (15 / 100)
else:
    tax = "25%"
    tax_rate = salary * (25 / 100)

print(f"salary : {salary}  tax : {tax}  tax_rate : {tax_rate}")


'''Q2. Write a function that takes two integers and prints all even
numbers between them (inclusive).'''

a = int(input("a :"))
b = int(input("b :"))


def evens_between(a, b):
    start = min(a, b)
    end = max(a, b)
    for num in range(start, end + 1):
        if num % 2 == 0:
            print("\t", num)


evens_between(a, b)


'''Q3. Write a function that prints the digits of a number.
For eg: 312, there are 3 digits in it: 3, 1 and 2 & we need to print them.'''

n = int(input("n :"))


def print_digits(n):
    if n == 0:
        print(0)
    n = abs(n)
    while n > 0:
        dig = n % 10
        print(dig)
        n = n // 10


print_digits(n)


'''Q4. Write a function to return the count of digits in a number.'''


def no_of_digits(n):
    if n == 0:
        return 1
    count = 0
    n = abs(n)
    while n > 0:
        count += 1
        n = n // 10
    return count


print("Digit count :", no_of_digits(n))
