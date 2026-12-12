class BankAccount:
    """حساب بانکی ساده با مدیریت امن موجودی"""

    def __init__(self, owner, balance):
        self.owner = owner          # ویژگی عمومی
        self.balance = balance      # از طریق setter بررسی می‌شود

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        """واریز"""
        if amount <= 0:
            raise ValueError("مبلغ واریز باید بیشتر از صفر باشد")
        self.balance += amount

    def withdraw(self, amount):
        """برداشت"""
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید بیشتر از صفر باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount


# تست کد
account = BankAccount("Ali", 5000)
print(account.balance)              # 5000

account.deposit(2000)
print(account.balance)              # 7000

account.withdraw(1000)
print(account.balance)              # 6000

# تلاش برای دادن مقدار منفی به موجودی
try:
    account.balance = -500
except ValueError as error:
    print("ValueError:", error)
