
# Exercise 5: Apply Polymorphism

# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    # Getter method
    def get_age(self):
        return self.__age


# Child Class: Student
class Student(Person):
    def study(self):
        print(self.name, "is studying")

    # Polymorphism
    def role(self):
        print(self.name, "is a student.")


# Child Class: Teacher
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")

    # Polymorphism
    def role(self):
        print(self.name, "is a teacher.")


# Creating Objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)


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
