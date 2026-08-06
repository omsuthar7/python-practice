### ASSIGNMENT - 4 ###

## topics : classes & objects, encapsulation, inheritance, abstraction, overriding, overloading

from abc import ABC, abstractmethod


'''Q1. Concept: Classes & Objects
Create a BankAccount class with attributes account_number, owner_name, and balance.
Add methods to deposit, withdraw, and check balance.'''

class BankAccount:
    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount

    def check_balance(self):
        return self.balance


account = BankAccount("ACC001", "Devil", 1000)
account.deposit(500)
account.withdraw(200)
print("Balance :", account.check_balance())


'''Q2. Concept: Classes & Objects
Create a Book class with title, author, list of reviews.
Add methods to add a review, count reviews, display all reviews.'''

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.reviews = []

    def add_review(self, review):
        self.reviews.append(review)

    def count_reviews(self):
        return len(self.reviews)

    def display_reviews(self):
        for review in self.reviews:
            print("-", review)


book = Book("Atomic Habits", "James Clear")
book.add_review("Great book!")
book.add_review("Life changing.")
print("\nReviews for", book.title, "-", book.count_reviews())
book.display_reviews()


'''Q3. Concept: Encapsulation
Create a Student class with private attributes _name, _roll_no, _marks.
Provide getter and setter methods with validation.'''

class Student:
    def __init__(self, name, roll_no, marks):
        self._name = name
        self._roll_no = roll_no
        self._marks = marks

    def get_name(self):
        return self._name

    def set_name(self, name):
        if name.strip() == "":
            print("Name cannot be empty!")
        else:
            self._name = name

    def get_roll_no(self):
        return self._roll_no

    def set_roll_no(self, roll_no):
        if 1 <= roll_no <= 100:
            self._roll_no = roll_no
        else:
            print("Roll number must be between 1 and 100!")

    def get_marks(self):
        return self._marks

    def set_marks(self, marks):
        if marks < 0:
            print("Marks cannot be negative!")
        else:
            self._marks = marks


student = Student("Devil", 12, 85)
student.set_marks(-5)
print("\n", student.get_name(), student.get_roll_no(), student.get_marks())


'''Q4. Concept: Function Overriding
Create a class Shape with a method area().
Create subclasses Circle, Rectangle, and Triangle that override area().'''

class Shape:
    def area(self):
        return 0


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 8)]
print()
for shape in shapes:
    print(type(shape).__name__, "area :", shape.area())


'''Q5. Concept: Inheritance
Create a base class Vehicle with brand and model.
Create subclasses Car and Bike that add seats (Car) and engine_cc (Bike).'''

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats


class Bike(Vehicle):
    def __init__(self, brand, model, engine_cc):
        super().__init__(brand, model)
        self.engine_cc = engine_cc


car = Car("Toyota", "Corolla", 5)
bike = Bike("Yamaha", "R15", 155)
print(f"\n{car.brand} {car.model}, seats: {car.seats}")
print(f"{bike.brand} {bike.model}, engine_cc: {bike.engine_cc}")


'''Q6. Concept: Abstraction
Create an abstract class Employee with an abstract method calculate_salary().
Create subclasses Intern, FullTimeEmployee, ContractEmployee that implement it differently.'''

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass


class Intern(Employee):
    def calculate_salary(self):
        return 10000


class FullTimeEmployee(Employee):
    def __init__(self, monthly_salary):
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class ContractEmployee(Employee):
    def __init__(self, hours_worked, rate_per_hour):
        self.hours_worked = hours_worked
        self.rate_per_hour = rate_per_hour

    def calculate_salary(self):
        return self.hours_worked * self.rate_per_hour


employees = [Intern(), FullTimeEmployee(50000), ContractEmployee(80, 500)]
print()
for emp in employees:
    print(type(emp).__name__, "salary :", emp.calculate_salary())


'''Q7. Concept: Constructor Overloading (with default parameters)
Create a class Person whose constructor works with name only, name+age, name+age+address.'''

class Person:
    def __init__(self, name, age=None, address=None):
        self.name = name
        self.age = age
        self.address = address


p1 = Person("Devil")
p2 = Person("Devil", 21)
p3 = Person("Devil", 21, "Delhi")
print(f"\n{p1.name}, {p1.age}, {p1.address}")
print(f"{p2.name}, {p2.age}, {p2.address}")
print(f"{p3.name}, {p3.age}, {p3.address}")


'''Q8. Concept: Instance & Class Attributes
Create a class Player with class variable player_count and instance variables name, level.
Track how many players were created.'''

class Player:
    player_count = 0

    def __init__(self, name, level=1):
        self.name = name
        self.level = level
        Player.player_count += 1


player1 = Player("Alex")
player2 = Player("Sam")
print("\nTotal players created :", Player.player_count)


'''Q9. Concept: Multiple Inheritance
Create classes Herbivore, Carnivore, Omnivore with attributes & methods.
Create a class Bear that inherits from all of them.'''

class Herbivore:
    def eats_plants(self):
        return True


class Carnivore:
    def eats_meat(self):
        return True


class Omnivore:
    def eats_both(self):
        return True


class Bear(Herbivore, Carnivore, Omnivore):
    pass


bear = Bear()
print("\nBear eats plants:", bear.eats_plants(), "| eats meat:", bear.eats_meat(), "| eats both:", bear.eats_both())


'''Q10. Concept: OOP Mini Project - Chat System
Create classes User, Message, ChatRoom that implement sending messages,
viewing chat history, and users joining/leaving the chatroom.'''

class User:
    def __init__(self, username):
        self.username = username


class Message:
    def __init__(self, sender, content):
        self.sender = sender
        self.content = content

    def __str__(self):
        return f"{self.sender.username}: {self.content}"


class ChatRoom:
    def __init__(self, name):
        self.name = name
        self.members = []
        self.history = []

    def join(self, user):
        self.members.append(user)
        print(f"{user.username} joined {self.name}")

    def leave(self, user):
        if user in self.members:
            self.members.remove(user)
            print(f"{user.username} left {self.name}")

    def send_message(self, sender, content):
        if sender in self.members:
            self.history.append(Message(sender, content))
        else:
            print(f"{sender.username} is not a member of {self.name}!")

    def view_history(self):
        for msg in self.history:
            print(msg)


print()
room = ChatRoom("Python Learners")
u1 = User("Devil")
u2 = User("Sam")
room.join(u1)
room.join(u2)
room.send_message(u1, "Hello everyone!")
room.send_message(u2, "Hi Devil!")
room.view_history()
room.leave(u2)
