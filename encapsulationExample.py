class BankAccount:

    def __init__(self,name,balance):
        self.name=name          #public
        self.__balance=balance  #Private

    def get_balance(self):
        return self.__balance
    
    def set_balance(self, newbalalce):
        self.__balance = newbalalce
    
acc1= BankAccount("Mayur", 1234)


print(acc1.name, acc1._BankAccount__balance)

acc1.set_balance(2345)

print(acc1.name, acc1._BankAccount__balance)