class Bank:
    def __init__(self,name, initial_deposit):
        self.name = name
        self.balance = initial_deposit
        print('Sucessfully Created and Account ✅')
        print(f'Account Name: {self.name} \nBalance: {self.balance}')
        print()

    def account_info(self):
        print(f'Account Name: {self.name} \nBalance: {self.balance}')
        print()

    def deposit(self, deposit):
        self.balance = self.balance + deposit
        print("Deposit is Succesful ✅")
        self.account_info()

    def viable_transaction(self,withdraw):
        if self.balance > withdraw:
            return True
        else:
            print(f"Balance is not sufficient {self.balance} ❌")
            print()

    def withdraw(self,withdraw):
        if self.viable_transaction(withdraw):
            self.balance = self.balance - withdraw
            print(f'Sucessfully Withdraw: {withdraw} ✅ ')
            self.account_info()
            print()


student1 = Bank("Mike", 500)
student1.deposit(10000)
student1.withdraw(500000)


