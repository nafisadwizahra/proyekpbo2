from bank_account import BankAccount

account = BankAccount("Celsi", 1000)

print("Owner:", account.owner)
print("Balance:", account.get_balance())

account.deposit(500)
print("After deposit:", account.get_balance())

account.withdraw(300)
print("After withdraw:", account.get_balance())