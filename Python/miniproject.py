# This is Number guessing App
import random
go=True
count=0
num = random.randint(1, 10)
while(go):
    number=int( input("Enter Number "))
    count=count+1
    if(num==number):
        print("You Win Number is {num}")
        go=False
    if(count>5):
        print("You Loss ! ")
    if(number>num):
        print("Enter Less Value ")
    
    if(number<num):
        print("Enter Big Value ")