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


# Create objects
student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)


# Student Information
print("Name:", student1.name)
print("Age:", student1.get_age())
student1.study()
student1.role()

# Teacher Information
print("Name:", teacher1.name)
print("Age:", teacher1.get_age())
teacher1.teach()
teacher1.role()