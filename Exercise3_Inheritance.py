
# Exercise 3: Apply Inheritance

# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    # Getter method
    def get_age(self):
        return self.__age


# Child Class
class Student(Person):
    def study(self):
        print(self.name, "is studying")


# Creating a Student object
student1 = Student("Lina", 20)


# Testing inherited features
print("Name:", student1.name)
print("Age:", student1.get_age())

# Calling the child's method
student1.study()
