import unittest
from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount("Celsi", 1000)

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.balance, 1500)

    def test_withdraw(self):
        self.account.withdraw(200)
        self.assertEqual(self.account.balance, 800)

    def test_insufficient_balance(self):
        result = self.account.withdraw(2000)
        self.assertEqual(result, "Insufficient balance")


if __name__ == "__main__":
    unittest.main()