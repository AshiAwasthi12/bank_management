"""BANK MANAGEMENT PROJECT"""      #terminal based project  # web based project
import json     ##database is where this need to be stored
import random   ##random is lib rary which contain fucntion like digit , ascii letter etc. and k it no of digit or letter 
import string
class Bank:
    database="data.json"
    data=[]   #data=[{}]
 
    try:
        with open("data.json","r") as fs:   #----> using it to avoid overwrting of data , data main dic banti jygi.
            data=json.loads(fs.read())
    except Exception as err:
        print(f"an error occured as {err}")


    @classmethod           #----->json main data dlna ka kaam.
    def __update(cls):
        with open("data.json","w") as fs:
            fs.write(json.dumps(Bank.data))

    def __generate_accountno():       
        digits=random.choices(string.digits , k=3)
        alpha=random.choices(string.ascii_letters , k=2)
        special=random.choices("!@#$%^&*()",k=2)
        id= digits + alpha + special
        random.shuffle(id)
        return "".join(id)     ##join merges all the string 

    def CreateAccount(self):
        info={
            "name":input("enter your name:"),
            "age":int(input("enter your age:")),
            "contact":int(input("enter your contact")),
            "email":input("enter your email:"),
            "pin":int(input("enter your pin:")),
            "accountNo.":Bank.__generate_accountno(),
            "balance":0
        }
        if info["age"]<18 or len(str(info["pin"]))!=4:
            print("account cannot be created")
        else:
            print("bank account created successfully")
            for key,value in info.items():
                print(f"{key}:{value}")
            Bank.data.append(info)
            Bank.__update()

    def depositeMoney(self):
        accountno=int(input("enter your account no."))
        pin=int(input("enter your pin no"))
        # user_data=[i for i in Bank.data if i["accountNo."]==accountno and i["pin"]==pin]----->!#LIST COMPREHENSION#! eska pura nihce lika hai
        user_data=[]
        for i in Bank.data:
            if i["accountNo."] == accountno and i["pin"] == pin:
                user_data.append(i)

        if user_data == False:
            print("no such user exists")
        else:
            amount=int(input("enter amount to deposite:"))

            if amount>10000 or amount<0:
                print("sorry too big amount")

            else:
                user[0]["balance"]+=amount
                Bank.__update()
                print("Money deposited successfully....")

    def withdrawMoney(self):
        accountNo=input("enter your account number:")
        pin = int(input("enter your 4 digigt pin:"))

        user=[]
        for i in Bank.data:
            if i["accountNo."]==accountNo and i["pin"]==pin:
                user.append(i)

        if user==False:
            print("no such user exists")
        else:
            amount=int(input("enter amount to withdraw:"))

            if user[0]["balance"]<amount:
                print("Insufficent funds....")

            else:
                user[0]["balance"]-= amount
                Bank.__update()
                print("money withdraw successfully....")

    def ShowDetails(self):
        accountNo=input("enter your account number:")
        pin=int(input("enter your 4 digit pin:"))

        user=[]
        for i in Bank.data:
            if i["accountNo."]==accountNo and i["pin"]==pin:
                user.append(i)

        for key,value in user[0].items():
            print(f"{key} -> {value}")

    def DeleteUser(self):
        accountno = input("enter your account no.:")
        pin=int(input("enter your 4 digit no."))

        user=[]
        for i in Bank.data:
            if i["accountno."] == accountno and i["pin"]==pin :
                user.append(i)

        if user == False:
            print("no such user exists...")
        else:
            check= input("do you really wnat to delete your acoount(Y/N):")
            if check=='N' or check=='n':
                print("BYpassed")
            else:
                Bank.data.remove(user[0])
                Bank.__update()
                print("User deleted successfully")

    def updatedetails(self):
        accountno = input("enter your accountnumber:")
        pin=int(input("enter your pin:"))

        user=[]

        for i in Bank.data:
            if i["accountno."]==accountno and i["pin"]==[pin]:
                user.append(i)
        if user == False:
            print("no such user exists....")

        else:
            print("you cannot update account number and your balance")

            print("fill the details you want to update and leave it empty if no change")

            new_info={
                "name":input("enter your new name:"),
                "pin":input("enter youor new pin"),
                "age":input("enter your age:"),
                "email":input("enter your new mail:"),
                "contact": input("enter your new contact:")
                }
            if new_info["name"]=="":
                new_info["name"]= user[0]["name"]

            if new_info["pin"]=="":
                new_info["pin"]=user[0]["pin"]

            if new_info["age"]=="":
                new_info["age"]=user[0]["age"]

            if new_info["email"]=="":
                new_info["email"]= user[0]["email"]

            if new_info["contact"]=="":
                new_info["contact"]=user[0]["contact"]

            new_info["accountNo."]=user[0]["accountno."]
            new_info["balance"]=user[0]["balance"]

            if type(new_info["pin"])==str:
                new_info["pin"]= int(new_info["pin"])

            if type(new_info["age"])==str:
                new_info["age"]= int(new_info["age"])

            if type(new_info["contact"])==str:
                new_info["contact"]= int(new_info["contact"])

            for i in new_info:
                if new_info[i]==user[0][i]:
                    continue
                else:
                    user[0][i]=new_info[i]
            Bank.__update()
            print("details updated successfully...")

print("press 1 for creating account")
print("press 2 for depositing money")
print("press 3 for withdrawing money")
print("press 4 for showing details")
print("press 5 for updating details")
print("press 6 for removing records")

user=Bank()
while True:
    choice=int(input("enter your choice:"))
    if choice==0:
        print("BYE....")
        break
choice=int(input("enter your choice"))
if choice==1:
    user.CreateAccount()

if choice==2:
    user.depositeMoney()

if choice==3:
    user.withdrawMoney()

if choice==4:
    user.ShowDetails()

if choice==5:
    user.updatedetails()

if choice==6:
    user.DeleteUser()

