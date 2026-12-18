
# Exercise 8: Add a Guidance Counselor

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


# Child Class: Guidance Counselor
class GuidanceCounselor(Person):
    def assist_students(self):
        print(self.name, "is assisting students")

    def role(self):
        print(self.name, "is a guidance counselor.")


# Creating Objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)
counselor1 = GuidanceCounselor("Ms. Anna", 35)


# Displaying Student Information
print("Name:", student1.name)
print("Age:", student1.get_age())
student1.study()
student1.role()

# Displaying Teacher Information
print("Name:", teacher1.name)
print("Age:", teacher1.get_age())
teacher1.teach()
teacher1.role()

# Displaying Principal Information
print("Name:", principal1.name)
print("Age:", principal1.get_age())
principal1.manage_school()
principal1.role()

# Displaying Guidance Counselor Information
print("Name:", counselor1.name)
print("Age:", counselor1.get_age())
counselor1.assist_students()
counselor1.role()
