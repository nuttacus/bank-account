import unittest

from account import Account


class TestAccount(unittest.TestCase):
    def setUp(self):
        Account.accounts_created = 0

    def test_initial_balance(self):
        account = Account(100)

        self.assertEqual(account.balance, 100)
        self.assertEqual(Account.accounts_created, 1)

    def test_default_initial_balance(self):
        account = Account()

        self.assertEqual(account.balance, 0)

    def test_deposit_increases_balance(self):
        account = Account(100)

        account.deposit(50)

        self.assertEqual(account.balance, 150)

    def test_withdraw(self):
        account = Account(100)

        account.withdraw(30)

        self.assertEqual(account.balance, 70)

    def test_withdraw_more_than_balance_raises(self):
        account = Account(100)

        with self.assertRaises(ValueError):
            account.withdraw(500)

    def test_deposit_rejects_non_positive_amount(self):
        for amount in (0, -10):
            with self.subTest(amount=amount):
                account = Account(100)

                with self.assertRaisesRegex(
                    ValueError, "Deposit amount must be positive"
                ):
                    account.deposit(amount)

    def test_withdraw_rejects_invalid_amount(self):
        for amount in (0, -10, 101):
            with self.subTest(amount=amount):
                account = Account(100)

                with self.assertRaisesRegex(
                    ValueError,
                    "Insufficient funds or invalid withdrawal amount",
                ):
                    account.withdraw(amount)

    def test_negative_initial_balance_is_rejected(self):
        with self.assertRaisesRegex(
            ValueError, "Initial balance cannot be negative"
        ):
            Account(-1)

    def test_accounts_created_counts_instances(self):
        Account()
        Account(50)

        self.assertEqual(Account.accounts_created, 2)

    def test_repr(self):
        account = Account(125)

        self.assertEqual(repr(account), "Account(balance=125)")
