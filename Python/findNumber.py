# This is Number guessing App
import random
go=True
count=0
num = random.randint(1, 10)
cnt=0
while(go):
    number=int( input("Enter Number "))
    cnt+=1
    if(num==number):
        print(f"You Win  Tolal Attempt is {cnt}")
        go=False
    if(cnt>5):
        go=False
        print(f"You Loss Because Attempt is {cnt}  > 5 ")
    if(count>5):
        print("You Loss ! ")
    if(number>num):
        print("Enter Less Value ")
    
    if(number<num):
        print("Enter Big Value ")