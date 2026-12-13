from abc import ABC, abstractmethod


# Abstract Parent Class
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age

    @abstractmethod
    def role(self):
        pass


# Student Class
class Student(Person):
    def study(self):
        print(self.name, "is studying")

    def role(self):
        print(self.name, "is a student")


# Teacher Class
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")

    def role(self):
        print(self.name, "is a teacher")


# Principal Class
class Principal(Person):
    def manage_school(self):
        print(self.name, "is managing the school")

    def role(self):
        print(self.name, "is the principal")


# Create Objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 50)


# Place objects in one list
people = [student1, teacher1, principal1]


# Demonstrate Polymorphism
for person in people:
    print("Name:", person.name)
    print("Age:", person.get_age())
    person.role()
    print()nts()