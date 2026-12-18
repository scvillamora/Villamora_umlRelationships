
# Exercise 9: Demonstrate All Four Pillars

# Importing ABC and abstractmethod
from abc import ABC, abstractmethod


# Abstract Parent Class
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    # Getter method
    def get_age(self):
        return self.__age

    # Abstract method
    @abstractmethod
    def role(self):
        pass


# Child Class: Student
class Student(Person):
    def study(self):
        print(self.name, "is studying")

    def role(self):
        print(self.name, "is a student.")


# Child Class: Teacher
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")

    def role(self):
        print(self.name, "is a teacher.")


# Child Class: Principal
class Principal(Person):
    def manage_school(self):
        print(self.name, "is managing the school")

    def role(self):
        print(self.name, "is the principal")


# Creating Objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)


# Storing objects in one list
people = [student1, teacher1, principal1]


# Using the same method for every object
for person in people:
    print("Name:", person.name)
    print("Age:", person.get_age())
    person.role()
    print()  # Adds a blank line
