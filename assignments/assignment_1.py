### ASSIGNMENT - 1 ###

## topics : variables, input(), type(), operators, type casting

'''Q1. Write a program that asks the user for their name and age, then prints a sentence'''

name = input("Enter your name :")
age = int(input("Enter your age :"))
print("Hello,", name, "! your age is", age)


'''Q2. Take two numbers as input from the user and print their sum, difference, product, and quotient.'''

n1 = int(input("Enter number 1 :"))
n2 = int(input("Enter number 2 :"))
print("Sum ", n1, "+", n2, "=", n1 + n2)
print("Difference ", n1, "-", n2, "=", n1 - n2)
print("Product ", n1, "*", n2, "=", n1 * n2)
print("Quotient ", n1, "/", n2, "=", n1 / n2)


'''Q3. Ask the user to enter two integers and one float. Convert them all to floats and print their average.'''

i1 = int(input("Enter integer 1 :"))
i2 = int(input("Enter integer 2 :"))
f1 = float(input("Enter float :"))
print("AVG of all =", (float(i1) + float(i2) + f1) / 3)


'''Q4. The user enters a string containing a number (e.g., "77"). Convert it to: int, float and str again and print types'''

num = input("Enter a number :")
print(num, type(num))
num = int(num)
print(num, type(num))
num = float(num)
print(num, type(num))
num = str(num)
print(num, type(num))


'''Q5. Evaluate and print the result of the following expression: x = 10 + 3 * 2 ** 2 '''
print(10 + 3 * 2 ** 2)


'''Q6. Write a program to swap values of two numbers entered by the user.'''

a = int(input("Enter A :"))
b = int(input("Enter B :"))
print("a is ", a, "b is", b)
temp = a
a = b
b = temp
print("now a is ", a, "and b is", b)


'''Q7. Ask the user for a temperature in Celsius (string input).
Convert it to float, then calculate and print temperature in Fahrenheit.
Conversion formula: FahrenheitTemp = (CelsiusTemp * (9/5)) + 32'''

Tc = float(input("Enter temperature in Celsius :"))
print("Temperature in Fahrenheit :", (Tc * (9 / 5)) + 32)


'''Q8. Take the radius (r) as user input and print the area.'''

radius = float(input("Enter radius of circle :"))
print("Area is :", 3.14 * radius * radius)


'''Q9. Ask the user for: Principal (P), Rate (R), Time (T). Compute simple interest:'''

p = float(input("Enter principal(p) :"))
r = float(input("Enter rate(r) :"))
t = float(input("Enter time(t) :"))
print("Simple Interest = ", (p * r * t) / 100)


'''Q10. Take a decimal number as input (like 77.07) and output its:
integer part - 77, fractional part - .07'''

number = float(input("Enter number :"))
int_part = int(number)
fractional_part = number - int_part

print("Int part :", int_part)
print("Fractional part :", fractional_part)
print("Fractional part (rounded) :", round(fractional_part, 2))
