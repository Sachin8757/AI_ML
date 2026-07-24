import json
import random
import string
from pathlib import Path




class Bank:
    database='data.json'
    data=[]

    try:
        if Path(database).exists():
            with open(database) as fs:
                data=json.loads(fs.read())
        else:
            print("No such file exist")

    except Exception as err:
        print(f"an exception occured as {err}")

    def deposit(self):
        accNumber=input("Please Enter your Account Number:- ")
        pin=int(input("Please Enter your Pin:- "))
        userData=[i for i in Bank.data if i["accountNo"]==accNumber and i["pin"]==pin]
        
        if userData==False:
            print("Sorry no data found")
        else:
            amount=int(input("Enter Amount:- "))
            if amount>10000 or amount<500:
                print("Sorry Amount should Be Grater Than 500 and Less Than 10000")
            else:   
                print(userData)
                userData[0]['balance']+=amount
                Bank.__update()
                print("Amount deposited Successfully")
                print(userData)


    def Withdraw(self):
        accNumber=input("Please Enter your Account Number:- ")
        pin=int(input("Please Enter your Pin:- "))
        userData=[i for i in Bank.data if i["accountNo"]==accNumber and i["pin"]==pin]
        
        if userData==False:
            print("Sorry no data found")
        else:
            amount=int(input("Enter Amount:- "))
            if userData[0]['balance']<amount:
                print(f"Sorry Amount should Less Than {userData[0]['balance']}")
            else:   
                print(userData)
                userData[0]['balance']-=amount
                Bank.__update()
                print("Amount Withdraw Successfully")
                print(userData)

 
        
    @classmethod 
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    @classmethod
    def __accountgenerate(cls):
        num=random.choices(string.digits,k=5)

        id=num
        random.shuffle(id)
        return "".join(id)


    def createaccount(self):
        newdata={
            "name":input("Tell Your name :-"),
            "age": int(input("Tell your age :-")),
            "email":input("Tell your email"),
            "pin":int(input("tell your pin :-")),
            "accountNo":Bank.__accountgenerate(),
            "balance":0
        }
        # if(newdata.accountNo)
        if newdata['age']<18 or len(str(newdata['pin']))!= 4:
            print("sorry you cannot create your account")
        else:
            print("Account has been created successfully")
            for i in newdata:
                print(f"{i} : {newdata[i]}")
            print("please note down your account number")
            Bank.data.append(newdata)
            Bank.__update()
    

        

while True: 
    user=Bank()
    print("Press 1 for Creating an account")
    print("Press 2 for Depositing the Money in the Bank")
    print("Press 3 for withdrawing the money")
    print("Press 4 for Details")
    print("Press 5 for updating the details")
    print("Press 6 for deleting your account")

    check=int(input("tell Your response:- "))

    if check==1:
        user.createaccount()
    elif check==2:
        user.deposit()
    elif check==3:
        user.Withdraw()
