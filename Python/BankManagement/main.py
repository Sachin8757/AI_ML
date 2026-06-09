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

    def createaccount(self):
        newdata={
            "name":input("Tell Your name :-"),
            "age": int(input("Tell your age :-")),
            "email":input("Tell your email"),
            "pin":int(input("tell your pin :-")),
            "accountNo":1234,
            "balance":0
        }
        if newdata['age']<18 or len(str(newdata['pin']))!= 4:
            print("sorry you cannot create your account")
        else:
            print("Account has been created successfully")
            for i in newdata:
                print(f"{i} : {newdata[i]}")
            print("please note down your account number")

            # Bank.update(newdata)
    
    def deposit(self):
        pass

        
    # @Staticmethod
    # def update():
        







# while True: 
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
