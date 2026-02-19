
#Abstration=> Hiding the implementation details of a class and only
#showing the essential features to the user.

class Car:
    def __init__(self):
        self.acc =False
        self.brk=False
        self.clutch=False

    def start(self):
        self.clutch =True
        self.acc =True
        print("Car started..")

car1 =Car()
car1.start()

# Create Acount class with 2 atributes - balance & account no.
#Create methods for debit, credit & printing the balance.

class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    #debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("total balance = ", self.get_balance())

    def credit(self, amount):
        self.balance += amount
        print("Rs. ", amount, "was credited")
        print("total balance = ", self.get_balance())

    def get_balance(self):
        return self.balance

acc1 = Account(10000, 12345)
# print(acc1.balance)
# print(acc1.account_no)

acc1.debit(1000)
acc1.credit(500)
acc1.credit(40000)
acc1.debit(10000)