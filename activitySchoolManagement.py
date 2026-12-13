class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age


# Child class
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")


# Create an object
teacher1 = Teacher("Mona", 30)

# Test inherited features
print("Name:", teacher1.name)
print("Age:", teacher1.get_age())

# Call teach method
teacher1.teach()