class Animal:
    def __init__(self):
        self.name = "Dog"
        self.age = 3

animal = Animal()

print(animal.name)
print(animal.age)

class Phone:
    def __init__(self):
        self.brand = "iPhone"
        self.model = "15 Pro"

phone = Phone()

print(phone.brand)
print(phone.model)

class Student:
    def __init__(self):
        self.age = 18
        self.name = "Alex"

student = Student()

print(student.name)
print(student.age)

class Book:
    def __init__(self):
        self._title = "Harry Potter"
        self._author = "J.K. Rowling"

book = Book()

print(book._title)
print(book._author)

class Student:
    def __init__(self):
        self.__name = "Alex"
        self.__age = 18

student = Student()

print(student._Student__name)
print(student._Student__age)

