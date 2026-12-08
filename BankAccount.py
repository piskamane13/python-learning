class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("начальный баланс не может быть отрицательным")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("сумма должна быть положительной")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("сумма должна быть положительной")
        if amount > self.balance:
            raise ValueError("недостаточно средств")
        self.balance -= amount

    def __str__(self):
        return f"Счёт {self.owner}: {self.balance} руб."

if name == "__main__":
    account = BankAccount("Иван", 1000)
    account.deposit(500)
    print(account)

    try:
        account.withdraw(5000)
    except ValueError as e:
        print("Ошибка:", e)

    account.withdraw(300)
    print(account)