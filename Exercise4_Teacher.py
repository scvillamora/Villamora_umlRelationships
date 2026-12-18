
# Exercise 4: Create the Teacher Class

# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    # Getter method
    def get_age(self):
        return self.__age


# Child Class
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")


# Creating a Teacher object
teacher1 = Teacher("Mona", 30)


# Testing inherited features
print("Name:", teacher1.name)
print("Age:", teacher1.get_age())

# Calling the child's method
teacher1.teach()
