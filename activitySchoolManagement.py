class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age  # Private attribute

    def get_age(self):
        return self._age


# Create an object
person1 = Person("Lina", 20)

# Display information
print("Name:", person1.name)
print("Age:", person1.get_age())

# Accessing _age through get_age() provides controlled access
# and protects the data from direct modification.