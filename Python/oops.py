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
class Factory:
    def __init__(self,material,zips):
        self.material=material
        self.zips=zips
    
class BhopalFactory(Factory):
    def __init__(self,material,zips,color):
        super().__init__(material,zips)
        self.color=color
    
class PuneFactory(BhopalFactory):
    def __init__(self,material,zips,color,poket):
        super().__init__(material,zips,color)
        self.poket=poket

    def show(self):
        print(f"Your Item is {self.material}, zips size is {self.zips}, color is {self.color}, and quntity are {self.poket}")
        

obj=PuneFactory("bag",5,"red",10)
obj.show()


