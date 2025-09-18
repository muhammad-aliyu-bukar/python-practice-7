class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self.balance = balance
   
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount:.2f} into {self.owner}'s account. New balance: {self.balance:.2f}")
        else:
            print("Invalid deposit amount. Please enter a positive value.")
   
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount:.2f} from {self.owner}'s account. New balance: {self.balance:.2f}")
        elif amount <= 0:
            print("Invalid withdrawal amount. Please enter a positive value.")
        else:
            print("Insufficient funds.")
   
    def display(self):
        print(f"Account Owner: {self.owner}")
        print(f"Account Balance: {self.balance:.2f}")
account = BankAccount("muhammad", 1000)
account.display()
account.deposit(500)
account.withdraw(200)
account.withdraw(1500)
account.display()

#the `BankAccount` class is defined with an initializer method (`__init__`) that sets the `owner` and `balance` attributes.
#`deposit` method adds the specified amount to the account balance if the amount is positive.
#`withdraw` method subtracts the specified amount from the account balance if the amount is positive and there are sufficient funds.
#`display` method prints the account owner's name and the current balance.




class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = float(balance)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('Deposit amount must be positive')
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('Withdrawal amount must be positive')
        if amount > self.balance:
            # not enough funds
            print(f"Insufficient funds for {self.owner}: tried to withdraw {amount}, balance {self.balance}")
            return False
        self.balance -= amount
        return True

    def display(self):
        print(f"Owner: {self.owner}, Balance: {self.balance:.2f}")


if __name__ == '__main__':
    # Created several accounts
    accounts = [
        BankAccount('aliyu', 100),
        BankAccount('bukar', 50),
        BankAccount('muhammad', 0),
    ]

    # Simulate some deposits and withdrawals
    operations = [
        ('deposit', 'aliyu', 50),
        ('withdraw', 'buakr', 30),
        ('withdraw', 'muhammad', 10),  # should fail
        ('deposit', 'muhammad', 100),
        ('withdraw', 'muhammad', 25),
    ]

    #helper to find account by owner
    def find_account(owner_name):
        for acc in accounts:
            if acc.owner == owner_name:
                return acc
        return None

    for op, owner, amount in operations:
        acc = find_account(owner)
        if acc is None:
            print(f"Account for {owner} not found")
            continue
        if op == 'deposit':
            acc.deposit(amount)
        elif op == 'withdraw':
            acc.withdraw(amount)

    # Display final balances
    for acc in accounts:
        acc.display()