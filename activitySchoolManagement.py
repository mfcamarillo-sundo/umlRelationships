class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age


# Child class
class Student(Person):
    def study(self):
        print(self.name, "is studying")


# Create an object
student1 = Student("Lina", 20)

# Test inherited features
print("Name:", student1.name)
print("Age:", student1.get_age())

# Call study method
student1.study()