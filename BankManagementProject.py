class bankaccount:
    def __init__(self,owner,pin,balance = 0):

        self.owner = owner
        self.pin = pin
        self.balance = balance
        self.attempts = 0

    def verify_pin(self,pin):
        if self.attempts > 2:
            print("Account Has Been Locked!!!!")
            return False
        
        if pin ==self.pin:
            self.attempts = 0
            return True
        else:
            self.attempts += 1
            print(f"Wrong Pin ,Remaining Attempts {2 - self.attempts}")
            return False
        
    def deposite(self,pin,amount):
        if self.verify_pin(pin):
            if amount > 0:
                self.balance += amount
                print(f"you deposite taka: {amount} your new balance is {self.balance}")

            else:
                print("Wrong amount")

    def withdraw(self,pin,amount):
        if self.verify_pin(pin):
            if amount > self.balance:
                print("Eto Beshi Taka Nai ")
            else:
                self.balance -=amount
                print(f"You Withdraw Taka {amount} new balance {self.balance}")

    def check_balance(self,pin):
        print(f"{self.owner} your new balanceis {self.balance} taka")

print("-------welcome to takid bank-----------")
name = input("Enter Your Name:")
pin = int(input("Enter Your Pin:"))
account1 = bankaccount("Takid",23456,1000)
print(f"Welcome {name} your account has been created your balance is 1000 taka\n")

while True:
    print("\n 1.Deposite\n 2.Withdraw\n 3.Check balance\n 4.Exit")
    choice = input("Enter Your Choice: ")
    if choice == '1':
        pin_try = int(input("Enter your pin:"))
        ammount =float(input("Enter Your Ammount of taka:"))
        account1.deposite(pin_try,ammount)

    elif choice == '2':
        pin_try = int(input("Enter your pin:"))
        ammount =float(input("Enter Your Ammount of taka:"))
        account1.withdraw(pin_try,ammount)

    elif choice == '3':
        pin_try = int(input("Enter your pin:"))
        account1.check_balance(pin_try)

    elif choice =='4':
        print("Thanks for Stay With Us,See you Next Time:::")
        break
    else:
        print("Your Choice Is Invalid!!Please choose (1-4):")
