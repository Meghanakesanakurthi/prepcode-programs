class Bank:
    def __init__(self,balance):
        self.__balance= balance
    def deposit(self,amount):
        if amount>0:
            self.__balance= self.__balance+amount
        else:
            print("balance")
    def withdrawal(self,amount):
        if amount<=self.__balance:
            self.__balance = self.__balance-amount
        else:
            print("null")
    def show(self):
        print(self.__balance)
account=Bank(5000)
account.deposit(0.53)
account.withdrawal(200)
account.show()