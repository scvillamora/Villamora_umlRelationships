
# Exercise 2: Apply Encapsulation

# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    # Getter method
    def get_age(self):
        return self.__age


# Creating an object
person1 = Person("Lina", 20)

# Displaying information
print("Name:", person1.name)
print("Age:", person1.get_age())


# Reflection:
# It is better to use get_age() because it protects
# the private attribute and allows controlled access.
