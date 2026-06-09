# print("This is oops.py file")


# Syntax of class

# class Factory:
#     a=12

#     def hello(self):
#         print("How are you")
    
#     print("hello how are you i am getting initialized")

# f=Factory() #Creating object 

# print(f.a) 


######### Here I Create New Factory Class ##############

# class Factory:
#     def __init__(self,material,zips,pockets):
#         self.material=material
#         self.zips=zips
#         self.pockets=pockets
#     def show(self):
#         print()

# rebook=Factory("leather",4,5)

# campus=Factory("nylon",3,3)

##########  Types of Attribute   ###########

# class Animal:
#     name="Lion"   # Class Attribute
#     def __init__(self,age):
#         self.age=age # instance Attribute

      


############# Inheritance  ##################

# in general terms inheritance property or any possession that comes to and heir

# class Animal:
#     def isAnimal (self):
#         print("Hey ! I am Animal")
    
    
# class Dog(Animal):
#     def Eat(self):
#         print("I am eating")



# d=Dog()
# d.isAnimal()

# class Animal:
#     def __init__(self,name):
#         self.name=name
    
#     def show(self):
#         print(f"hello your name is {self.name}")


# class Human(Animal):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age=age

#     def show(self):
#         print(f"hello your name is {self.name},{self.age}")


# animal1 = Animal("loin")
# person1 = Human("Sachin",23)

# animal1.show()

# person1.show()

############ Types of Inheritance ##############

# Single Inheritance

# class Animal:
#     def isAnimal (self):
#         print("Hey ! I am Animal")
    
    
# class Dog(Animal):
#     def Eat(self):
#         print("I am eating")


# Multiple Inheritance
# class Animal:
#     name1 = "Lion"
# class Human:
#     name2 = "Sachin"

# class Robots(Animal, Human):
#     name3 = "charli123"

# obj = Robots()

# print(obj.name3)


# Multilevel Inheritance
# class Factory:
#     def __init__(self,material,zips):
#         self.material=material
#         self.zips=zips
    
# class BhopalFactory(Factory):
#     def __init__(self,material,zips,color):
#         super().__init__(material,zips)
#         self.color=color
    
# class PuneFactory(BhopalFactory):
#     def __init__(self,material,zips,color,poket):
#         super().__init__(material,zips,color)
#         self.poket=poket

#     def show(self):
#         print(f"Your Item is {self.material}, zips size is {self.zips}, color is {self.color}, and quntity are {self.poket}")
        

# obj=PuneFactory("bag",5,"red",10)
# obj.show()

################# Polymorphism  ##############

# # method overriding 
# class Animal:
#     def show(self):
#         print("Hello I am akarsh")

# class Human(Animal):
#     def show(self):
#         print("This is Human class")


# obj = Human()
# obj.show()

# Method overloding is not exist in Python 
# Here i try method overloding 
# class Demo:
#     def show(self):
#         print("No argument")

#     def show(self, a):
#         print("One argument", a)

# obj = Demo()
# # obj.show() # Not work
# obj.show(12)   # Works


##############  Encapsulation  ################
# Polymorphism means one interface, many forms. The same method can behave differently for different objects.
# class Dog:
#     def sound(self):
#         print("Bark")

# class Cat:
#     def sound(self):
#         print("Meow")

# for animal in [Dog(), Cat()]:
#     animal.sound()
# Benefit: Flexibility and extensibility.

######### Access Modifier  ###################

# In Python, there are 3 types of access modifiers (access specifiers):

# Access Modifier	Syntax	Accessible From
# Public	name	Anywhere
# Protected	_name	Class and subclasses (by convention)
# Private	__name	Only inside the class
# 1. Public Access Modifier

# Members are accessible from anywhere.

# class Student:
#     name = "Sachin"

# obj = Student()
# print(obj.name)

# Output:

# Sachin
# 2. Protected Access Modifier

# A single underscore (_) indicates a protected member.

# class Student:
#     _name = "Sachin"

# class Child(Student):
#     def show(self):
#         print(self._name)

# obj = Child()
# obj.show()

# Output:

# Sachin

# Note: Python does not strictly enforce protection. You can still access _name from outside the class, but it is considered a convention that it should not be accessed directly.

# obj = Student()
# print(obj._name)   # Works, but not recommended
# 3. Private Access Modifier

# Double underscore (__) makes a member private.

# class Student:
#     __name = "Sachin"

#     def show(self):
#         print(self.__name)

# obj = Student()
# obj.show()

# Output:

# Sachin



############# Abstraction ###################
#  Absraction dosen't exist in python

# from abc import ABC,abstractmethod

# class abstract(ABC):
#     @abstractmethod
#     def perimeter(self):
#         pass

#     @abstractmethod
#     def area(self):
#         pass

# class Square(abstract):
#     def __init__(self,side):
#         self.side=side
    
#     def perimeter(self):
#         print("i have created")

#     def perimeter(self):
#         print("i have created")
    
#     def area(self):
#         print("I have created this")


# class Circle(abstract):
#     def __init__(self,radius):
#         self.radius=radius
    
#     def perimeter(self):
#         print("i have created")

#     def area(self):
#         print("I have created this")


# obj=Circle(5)
# obj=Square(23)

############# Dunder Method #################

# class Animal:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __str__(self):
#         return f"hello how are you and your name is {self.name}"
    
#     def __add__(self,other):
#         return f"Your sum of ages are {self.age + other.age}"
    
# obj=Animal("lion",12)
# obj2=Animal("dolphin",14)

# print(obj+obj2)

