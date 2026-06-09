########### Decorator #################
'''
def decorate(func):
    def wrapper():
        print("i print before calling hello function ")
        func()
        print("i print after calling hello function ")

    return wrapper

@decorate
def hello():
    print("hello I am akarsh vyas")

hello()



decorator using prametter

def decorate(func):
    def wrapper(a,b):
        print("the addition to your number are")
        func(a,b)
        print("Thankyou i hope you liked it")
    return wrapper


@decorate
def addition(a,b):
    print(f"your total is {a+b}")


addition(5,5)
'''


##############  Args ###############
'''
def addition(*args):
    sum=0
    for i in args:
        sum=sum+i
    print(sum)


addition(4,4,3,3,3,4,4,5,4,4,3,3) 
'''
############ Kwargs ###################

'''
def information(**kwargs):
    print("your information is /n /n")

    for i in kwargs:
        print(f"{i} : {kwargs[i]}")

information(name="Sachin Kumar ",age=22,designation="AI/ML")
'''


########## List, Dictionary and Set comphrehension ############
'''
labels=["even" if x % 2==0 else "odd" for x in range(5)]
print(labels

)
evens={x: x*x for x in range(10) if x%2==0}
print(evens)


usinguw_even_squares={x*x for x in range(10) if x%2 ==0}
print(usinguw_even_squares)
'''


############ Lambda Functions ############
'''
addition= lambda a,b : a+b

print(addition(5,4))

iseven= lambda a :"even" if a%2==0 else "odd"
print(iseven(5))
'''


# filter 
'''
def even(x):
    if x%2==0:
        return True
    else:
        return False

a= [1,2,3,4,5,6,7,8,9]

result=filter(even,a)
print(list(result))
'''

# map

'''
a=[1,2,3,4,5]
def double(x):
    return x*2

result =map(double,a)
print(list(result))
'''

###### Modules and Packages ###############

''' you have to create packages in another file and folder 
suppose other file name is math.py and in this file have tow function 

def addition(a,b):
    return a+b

def multification(a,b):
    return a*b

and in main file you have to import like this
method 1:-  from maths import addition
method 2:-  import maths

you can call like this

print(addition(2,4))

or 

print(maths.addition(3,5)) '''

