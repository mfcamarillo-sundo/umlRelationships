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


# Student Child Class
class Student(Person):
    def study(self):
        print(self.name, "is studying")

    def role(self):
        print(self.name, "is a student")


# Teacher Child Class
class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")

    def role(self):
        print(self.name, "is a teacher")


# Principal Child Class
class Principal(Person):
    def role(self):
        print(self.name, "is the principal")

    def manage_school(self):
        print(self.name, "is managing the school")


# Guidance Counselor Child Class
class GuidanceCounselor(Person):
    def role(self):
        print(self.name, "is the guidance counselor")

    def assist_students(self):
        print(self.name, "is assisting students")


# Create objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 50)
counselor1 = GuidanceCounselor("Ms. Ada", 35)


# Test Guidance Counselor
print("Name:", counselor1.name)
print("Age:", counselor1.get_age())
counselor1.role()
counselor1.assist_students()