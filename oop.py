# Object-Oriented Programming (OOP) is a programming approach based on classes and objects.

# It helps us write reusable, organized and structured code.
#  class:A class is a blueprint or template used to create objects.
# class Student:
#     name = "YUvi"
#     age = 23
# s1 = Student()
# print(s1.name)
# print(s1.age)
# Constructor (__init__):A constructor is a special method that runs automatically when we create an object.
class employee:
    def __init__(self,name,age, salary):
        self.name=name
        self.age=age
        self.salary=salary
    
    def simple_detail(self):
            print("Name :" ,self.name)
            print("Age:",self.age)
            print("salary:",self.salary)
    
class developer(employee):
    def coding(self):
        print(self.name,"is coding in python")
    
emp1=developer("Munish", 30, 45000)
emp1.simple_detail()
emp1.coding()
# Your next practice question
# Question: Create a class Person and a child class Teacher.

# Requirements:
# 1. Parent class: Person
# 2. Constructor: name, age
# 3. Method: person_details()
# 4. Child class: Teacher
# 5. Child method: teaching()
# 6. Create an object with name "Rahul" and age 30.
class person():
    def __init__(self,name,age ):
        self.name=name
        self.age=age
        
        
    def person_details(self):
        print("Name:",self.name)
        print("Age:",self.age)
class Teacher(person):
    def teaching(self):
        print(self.name,"tech them")
        
student1=Teacher("Rahul",23)
student1.person_details()
student1.teaching()
    
# multiple level  inherence
class grandfather:
        def property(self):
            print("grandfather own in home")
            
class father(grandfather):
    def business(self):
        print("father run a business")
        
class sun(father):
    def coding(self):
        print("sun doing a coding")
        
        
s1=sun()
s1.property()
s1.business()
s1.coding()
# Hierarchical Inheritance
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

class Cat(Animal):
    def sound(self):
        print("Cat is meowing")


d1 = Dog()
d1.eat()
d1.bark()

c1 = Cat()
c1.eat()
c1.sound()